"""Compile the reader edition from the reviewed Markdown selections."""

import argparse
import json
import os
import posixpath
import re
import sys
from functools import lru_cache
from html import escape
from pathlib import Path
from string import Template
from tempfile import NamedTemporaryFile
from urllib.parse import unquote, urlsplit
from xml.etree.ElementTree import tostring

from markdown_it import MarkdownIt
from tinyhtml5.parser import HTMLParser
from narrative import MOTTOS, SECTIONS, SOURCE, Narrative


TOOL = Path(__file__).resolve().parent
ROOT = TOOL.parents[1]
OUTPUT = ROOT / "exports/Nusantara_Dungeon_Official_Compendium.pdf"
EDITORIAL = "assets/documentation/compendium"
SOURCE_DIRS = (
    "01-world", "02-characters", "03-arsenal", "04-manifestations",
    "05-dungeon", "06-art-and-design",
)
MARKDOWN = MarkdownIt("commonmark").enable("table")
TAGS = {
    "a": {"href", "title"}, "p": {"align"}, "img": {"src", "alt", "title", "width"},
    "br": set(), "em": set(), "strong": set(), "blockquote": set(), "hr": set(),
    "ol": {"start"}, "ul": set(), "li": set(), "table": set(), "thead": set(),
    "tbody": set(), "tr": set(), "th": set(), "td": set(),
}


@lru_cache
def repository_file(relative):
    """Resolve with exact spelling, including on Windows."""
    path = ROOT
    for component in relative.split("/"):
        if component in ("", ".", "..") or component not in {p.name for p in path.iterdir()}:
            raise ValueError(f"Missing or incorrectly cased file: {relative}")
        path = path / component
    if path.resolve() != path or not path.is_file():
        raise ValueError(f"Expected a repository file without symlinks: {relative}")
    return path


def relative_url(current, url):
    parts = urlsplit(url)
    path = unquote(parts.path)
    if parts.scheme or parts.netloc or parts.query or path.startswith("/") or "\\" in path:
        raise ValueError(f"Expected a relative reference in {current}: {url}")
    return posixpath.normpath(posixpath.join(posixpath.dirname(current), path)) if path else current


def slug(title):
    return re.sub(r"[^\w -]", "", title.lower()).replace(" ", "-")


class MarkdownSource:
    def __init__(self, relative):
        parts = relative.split("/")
        if len(parts) != 3 or parts[0] != "docs" or parts[1] not in SOURCE_DIRS or not relative.endswith(".md"):
            raise ValueError(f"Source is outside the six volumes: {relative}")
        self.path = relative
        lines = repository_file(relative).read_text(encoding="utf-8").splitlines()
        self.sections = {}
        blocks = None
        tokens = MARKDOWN.parse("\n".join(lines))
        for index, token in enumerate(tokens):
            if token.type == "heading_open":
                title = tokens[index + 1].content
                if title in self.sections:
                    raise ValueError(f"Duplicate heading in {relative}: {title}")
                blocks = self.sections[title] = []
            elif blocks is not None and token.level == 0 and token.map:
                start, end = token.map
                blocks.append("\n".join(lines[start:end]).strip())

    def select(self, section, take=None, omit_images=()):
        if section not in self.sections:
            raise ValueError(f"Missing heading in {self.path}: {section}")
        blocks = self.sections[section]

        def unique(prefix):
            matches = [index for index, block in enumerate(blocks) if block.startswith(prefix)]
            if len(matches) != 1:
                raise ValueError(f"Expected one block for {prefix!r} in {self.path} / {section}")
            return matches[0]

        keep = {unique(prefix) for prefix in take} if take is not None else set(range(len(blocks)))
        for image in omit_images:
            matches = []
            for index, block in enumerate(blocks):
                if "<img" not in block:
                    continue
                nodes = HTMLParser(namespace_html_elements=False).parse_fragment(MARKDOWN.render(block))
                if (len(nodes) == 1 and nodes[0].tag == "p" and len(nodes[0]) == 1
                        and nodes[0][0].tag == "img" and nodes[0][0].get("src") == image
                        and not (nodes[0].text or "").strip() and not (nodes[0][0].tail or "").strip()):
                    matches.append(index)
            if len(matches) != 1:
                raise ValueError(f"Expected one standalone image {image!r} in {self.path} / {section}")
            keep.remove(matches[0])
        return "\n\n".join(block for index, block in enumerate(blocks) if index in keep)


def link(target, label, css_class=""):
    return f'<a class="{css_class}" href="#{target}">{escape(label)}</a>'


def navigation(previous, following, plate=None):
    neighbors = []
    for item, prefix, suffix in ((previous, "‹ ", ""), (following, "", " ›")):
        neighbors.append(link(item["id"], prefix + item["title"] + suffix) if item else "<span></span>")
    art = link(plate, "Papan konsep ›", "nav-plate") if plate else ""
    return f'<nav class="nav">{neighbors[0]}{link("contents", "Daftar isi")}{art}{neighbors[1]}</nav>'


class Publication:
    def __init__(self, manifest):
        self.manifest = manifest
        if SOURCE in manifest["sources"].values():
            raise ValueError(f"{SOURCE} can only be published through protected sections")
        self.narrative = Narrative(repository_file(SOURCE).read_text(encoding="utf-8"))
        self.sources = {name: MarkdownSource(path) for name, path in manifest["sources"].items()}
        self.assets = {}
        self.references = {(SOURCE, slug(title)): key for key, title in SECTIONS.items()}
        chapters = [chapter for volume in manifest["volumes"] for chapter in volume["chapters"]]
        self.reading_order = [
            *chapters, {"id": "beyond", "title": "Beyond the Veil"},
            *manifest["bonus"], {"id": "closing", "title": "Penutup"},
        ]
        for chapter in chapters + manifest["bonus"]:
            chapter_id = chapter["id"]
            if "protected" in chapter and (
                chapter["protected"] != chapter_id or chapter_id not in SECTIONS or chapter_id == "closing"
                or set(chapter) & {"take", "omit", "replace"}
            ):
                raise ValueError(f"Invalid protected section configuration for {chapter_id}")
            if profile := chapter.get("profile"):
                source = self.sources[profile]
                self.references[source.path, ""] = chapter_id
                self.references[source.path, "the-story"] = f"{chapter_id}--story"
                if chapter.get("integratedNarrative"):
                    self.references[source.path, "narrative"] = f"{chapter_id}--story"
                    self.references[source.path, "gameplay-fantasy"] = f"{chapter_id}--gameplay"
                if spoiler := chapter.get("inlineSpoiler"):
                    self.references[source.path, slug(spoiler["section"])] = spoiler["id"]
                    self.references[source.path, "beyond-the-veil"] = spoiler["id"]
            for part in chapter["parts"] + chapter.get("profileEnd", []):
                if "source" not in part:
                    continue
                source = self.sources[part["source"]]
                section = part["section"]
                self.references[source.path, slug(section)] = self.part_id(chapter_id, part)
                if section == chapter["title"] and not chapter_id.startswith("beyond-"):
                    self.references[source.path, ""] = chapter_id

    @staticmethod
    def part_id(chapter_id, part):
        return f'{chapter_id}--{slug(part["heading"])}' if "heading" in part else chapter_id

    def asset(self, relative):
        if not relative.startswith(("assets/branding/", "assets/concept/characters/", "assets/documentation/")):
            raise ValueError(f"Unapproved asset directory: {relative}")
        path = repository_file(relative)
        if path.suffix not in {".svg", ".png"}:
            raise ValueError(f"Unapproved asset type: {relative}")
        uri = path.as_uri()
        if uri not in self.assets:
            self.assets[uri] = path
        return uri

    def image(self, relative, alt="", css_class=""):
        return f'<img class="{css_class}" src="{escape(self.asset(relative))}" alt="{escape(alt)}">'

    def ornament(self, name, css_class="rule"):
        return self.image(f"{EDITORIAL}/ornaments/{name}.svg", css_class=css_class)

    def fragment(self, markdown, relative=None, quote_id=None, spoiler_context=False):
        if relative is not None:
            # Reject raw HTML before the HTML parser can repair or discard an element.
            tokens = MARKDOWN.parse(markdown)
            for token in tokens + [child for token in tokens for child in token.children or []]:
                if token.type in {"html_block", "html_inline"}:
                    raw_tags = re.findall(r"<\s*/?\s*([\w:-]+)|<(!--|!)", token.content)
                    if any(declaration or tag.lower() not in {"p", "br", "img", "a", "em", "strong"}
                           for tag, declaration in raw_tags):
                        raise ValueError(f"Unsupported raw HTML in {relative}")
        fragment = HTMLParser(namespace_html_elements=False).parse_fragment(MARKDOWN.render(markdown))
        for node in fragment.iter():
            if node is fragment:
                continue
            if node.tag not in TAGS or not set(node.attrib) <= TAGS[node.tag]:
                raise ValueError(f"Unsupported HTML in {relative or 'manifest'}: {node.tag}, {node.attrib}")
            if node.tag == "img":
                node.set("src", self.asset(relative_url(relative or "", node.attrib["src"])))
                node.attrib.pop("width", None)
            if node.tag != "a":
                continue
            url = node.attrib.get("href", "")
            parts = urlsplit(url)
            if url.startswith("#") and (not relative or (relative, slug(unquote(parts.fragment))) not in self.references):
                target = unquote(parts.fragment)
            elif relative and not (parts.scheme or parts.netloc or parts.query):
                path = relative_url(relative, url)
                target = self.references.get((path, unquote(parts.fragment)))
            else:
                target = None
            if target:
                if target.startswith("beyond-") and not spoiler_context:
                    target = "beyond"
                node.set("href", f"#{target}")
            else:
                node.tag = "span"
                node.attrib.clear()
        if quote_id:
            quotes = list(fragment.iter("blockquote"))
            if len(quotes) != 1:
                raise ValueError(f"Expected one quotation for {quote_id}")
            quotes[0].set("id", quote_id)
        return escape(fragment.text or "") + "".join(
            tostring(node, encoding="unicode", method="html") for node in fragment
        )

    def from_source(self, part, **options):
        if set(part) & {"take", "omit", "replace"}:
            raise ValueError(f'Publish the full designated section rather than selecting prose: {part["section"]}')
        source = self.sources[part["source"]]
        markdown = source.select(part["section"], omit_images=part.get("omitImages", ()))
        return self.fragment(markdown, source.path, **options)

    def part(self, chapter, part):
        heading = ""
        if title := part.get("heading"):
            level = part.get("level", 3)
            heading = f'<h{level} id="{self.part_id(chapter["id"], part)}">{escape(title)}</h{level}>'
        if "source" in part:
            label = f'<p class="eyebrow passage-label">{escape(part["label"])}</p>' if "label" in part else ""
            return heading + label + self.from_source(
                part, quote_id=part.get("quoteAnchor"), spoiler_context=chapter["id"].startswith("beyond-")
            )
        if relative := part.get("figure"):
            image = self.image(relative, part["alt"])
            return f'<figure class="schematic">{image}<figcaption>{escape(part["caption"])}</figcaption></figure>'
        if "note" in part:
            return f'<aside class="notes">{self.fragment(part["note"])}</aside>'
        if "palette" in part:
            swatches = "".join(f'<li><span></span>{escape(color)}</li>' for color in part["palette"])
            return (
                f'<figure class="palette"><ul>{swatches}</ul>'
                '<figcaption>Palet editorial Nusantara Dark Antiquarian untuk Compendium.</figcaption></figure>'
            )
        return heading + self.fragment(part["markdown"])

    def profile(self, chapter):
        source = self.sources[chapter["profile"]]
        title = chapter["title"]
        facts = self.fragment(source.select(title, take=["| Latar |"]), source.path)
        artwork = HTMLParser(namespace_html_elements=False).parse_fragment(
            source.select("Art & Character Design", take=["<p align="])
        )
        images = list(artwork.iter("img"))
        if len(images) != 1:
            raise ValueError(f"Expected one concept sheet in {source.path}")
        board = images[0]
        image_path = relative_url(source.path, board.attrib["src"])
        if image_path != f'assets/concept/characters/{chapter["id"]}-concept-sheet.png':
            raise ValueError(f'Unexpected concept sheet in {source.path}: {image_path}')
        plate_id = f'plate-{chapter["id"]}'
        picture = self.image(image_path, board.attrib["alt"], "art")
        following = self.reading_order[self.reading_order.index(chapter) + 1]
        plate = (
            f'<section class="plate" id="{plate_id}" style="--character-accent:{chapter["accent"]}">'
            f'<header><p class="eyebrow">Volume II · Papan konsep</p>'
            f'<h3>{escape(title)} · Papan konsep</h3></header>'
            f'<figure>{picture}<figcaption><strong>Concept draft — bukan aset produksi final.</strong> '
            f'{escape(chapter["plate"])}</figcaption></figure>'
            f'<nav class="nav">{link(chapter["id"], "‹ Profil karakter")}{link("contents", "Daftar isi")}'
            f'{link(following["id"], following["title"] + " ›")}</nav>'
            '</section>'
        )
        return facts, plate

    def protected_story(self, key, blocks):
        html = self.fragment("\n\n".join(blocks), SOURCE, quote_id="royal-decree" if key == "calamity" else None)
        return f'<div class="v3-story" data-v3-role="story">{html}</div>'

    def chapter(self, chapter):
        index = self.reading_order.index(chapter)
        chapter_id = chapter["id"]
        profile_html, plate = self.profile(chapter) if "profile" in chapter else ("", "")
        accent = f' style="--character-accent:{chapter["accent"]}"' if plate else ""
        classes = "chapter character" if plate else "chapter"
        if chapter.get("newPage"):
            classes += " new-page"
        body = "".join(self.part(chapter, part) for part in chapter["parts"])
        title_attr = scope_attr = identity = ""
        if key := chapter.get("protected"):
            blocks = self.narrative.blocks(key)
            title_attr = ' data-v3-role="title"'
            scope_attr = f' data-v3="{key}"'
            if key in MOTTOS:
                identity_html = self.fragment("\n\n".join(blocks[:2]), SOURCE)
                identity = f'<div class="v3-identity" data-v3-role="identity">{identity_html}</div>'
                integrated = chapter.get("integratedNarrative", False)
                label = "Narrative · Approved" if integrated else "Public Narrative V3 · Draf kandidat"
                heading = "Narrative" if integrated else "The Story"
                body = (
                    f'<h3 id="{key}--story">{heading}</h3>'
                    f'<p class="eyebrow passage-label">{label}</p>'
                    + self.protected_story(key, blocks[2:]) + body
                )
                if spoiler := chapter.get("inlineSpoiler"):
                    source = self.sources[spoiler["source"]]
                    markdown = source.select(spoiler["section"])
                    # The GitHub profile has a collapsible details wrapper. Publish
                    # its complete prose, not the wrapper, on a separately gated page.
                    suffix = "\n\n</details>"
                    if not markdown.endswith(suffix):
                        raise ValueError(f"Missing spoiler details boundary in {source.path}")
                    spoiler_html = self.fragment(markdown[:-len(suffix)], source.path, spoiler_context=True)
                    gameplay_id = f"{key}--gameplay"
                    body += (
                        '<aside class="spoiler-warning">'
                        '<h3>Beyond the Veil</h3>'
                        '<p>Bagian opsional ini mengandung spoiler manifestasi akhir.</p>'
                        f'<p>{link(spoiler["id"], "Buka spoiler ›")} · {link(gameplay_id, "Lewati ke Gameplay ›")}</p>'
                        '</aside>'
                        f'<div class="new-page" id="{spoiler["id"]}">'
                        '<p class="eyebrow">Peringatan spoiler · Beyond the Veil</p>'
                        f'<p>{link(gameplay_id, "Lewati ke Gameplay ›")}</p>'
                        f'{spoiler_html}</div>'
                    )
            else:
                body += self.protected_story(key, blocks)
        nav = navigation(
            self.reading_order[index - 1] if index else None,
            self.reading_order[index + 1],
            f"plate-{chapter_id}" if plate else None,
        )
        if ending := chapter.get("profileEnd"):
            notes = "".join(self.part(chapter, part) for part in ending)
            end_classes = "profile-end new-page" if chapter.get("inlineSpoiler") else "profile-end"
            body += f'<div class="{end_classes}">{notes}{nav}</div>'
            nav = ""
        return (
            f'<section class="{classes}" id="{chapter_id}"{accent}{scope_attr}>'
            f'<h2 class="chapter-title"{title_attr}>{escape(chapter["title"])}</h2>{identity}{profile_html}{body}{nav}'
            f'</section>{plate}'
        )

    def volume(self, volume):
        numeral, title = volume["numeral"], volume["title"]
        lines = "<br>".join(escape(line) for line in volume.get("bandLines", [title]))
        band = self.image(f'{EDITORIAL}/volumes/{volume["asset"]}-band.svg')
        chapters = "".join(self.chapter(chapter) for chapter in volume["chapters"])
        return (
            f'<section class="volume new-page" id="{volume["id"]}">'
            f'<div class="volume-band">{band}<div class="band-text">'
            f'<p class="eyebrow volume-label">Volume {numeral}</p>'
            f'<h1 aria-label="{escape(title)}">{lines}</h1></div></div>{chapters}</section>'
        )

    def contents(self):
        rows = []
        for volume in self.manifest["volumes"]:
            rows.append(
                f'<a class="toc-entry toc-volume" href="#{volume["id"]}">'
                f'<span class="numeral">{volume["numeral"]}</span><span>{escape(volume["title"])}</span></a>'
            )
            rows.extend(link(chapter["id"], chapter["title"], "toc-entry toc-chapter")
                        for chapter in volume["chapters"])
        rows.extend([
            link("beyond", "Beyond the Veil · Bagian opsional", "toc-entry toc-bonus"),
            link("closing", "Penutup", "toc-entry toc-bonus"),
        ])
        return "".join(rows)

    def render_html(self):
        original = self.image("assets/branding/the-price-of-desire.svg", css_class="original-rule")
        return Template((TOOL / "template.html").read_text(encoding="utf-8")).substitute(
            css=(TOOL / "print.css").read_text(encoding="utf-8"),
            frame=self.ornament("cover-frame", "frame"),
            seal=self.ornament("cover-seal", "seal"),
            dark_rule=self.ornament("chapter-rule-dark"),
            light_rule=self.ornament("chapter-rule-light"),
            original_rule=original,
            epigraph=self.fragment(self.narrative.blocks("closing")[0], SOURCE),
            contents=self.contents(),
            volumes="".join(self.volume(volume) for volume in self.manifest["volumes"]),
            bonus_index="".join(f'<li>{link(chapter["id"], chapter["title"])}</li>'
                                for chapter in self.manifest["bonus"]),
            bonus="".join(self.chapter(chapter) for chapter in self.manifest["bonus"]),
            closing=self.protected_story("closing", self.narrative.blocks("closing")),
        )


def build(output, publication):
    from weasyprint import HTML
    from weasyprint.urls import FatalURLFetchingError, URLFetcher

    if output.suffix.lower() != ".pdf":
        raise ValueError(f"Output must be a PDF: {output}")
    html = publication.render_html()
    tree = HTMLParser(namespace_html_elements=False).parse(html)
    publication.narrative.check_html(tree)
    ids = [node.get("id") for node in tree.iter() if "id" in node.attrib]
    if len(set(ids)) != len(ids):
        raise ValueError("Duplicate publication IDs")

    class LocalAssets(URLFetcher):
        def fetch(self, url, headers=None):
            if url not in publication.assets:
                raise FatalURLFetchingError(f"Blocked resource outside the publication assets: {url}")
            return super().fetch(url, headers)

    fetcher = LocalAssets(allowed_protocols=("file",), allow_redirects=False, fail_on_errors=True)
    try:
        document = HTML(string=html, url_fetcher=fetcher).render()
    except FatalURLFetchingError as error:
        raise ValueError(str(error)) from error
    anchors = {target for page in document.pages for target in page.anchors}
    for page in document.pages:
        for kind, target, *_ in page.links:
            if kind != "internal" or target not in anchors:
                raise ValueError(f"Invalid publication link: {kind} {target}")

    output.parent.mkdir(parents=True, exist_ok=True)
    # Stage on the same filesystem so the existing edition survives a failed build.
    with NamedTemporaryFile(dir=output.parent, prefix=f".{output.stem}-", suffix=".tmp", delete=False) as handle:
        staged = Path(handle.name)
    try:
        document.write_pdf(staged, optimize_images=True, pdf_tags=True)
        os.replace(staged, output)
    finally:
        staged.unlink(missing_ok=True)
    print(f"{output} ({len(document.pages)} pages, {output.stat().st_size:,} bytes)")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    mirrors = parser.add_mutually_exclusive_group()
    mirrors.add_argument("--check-mirrors", action="store_true", help="verify V3 regions without writing or rendering")
    mirrors.add_argument("--sync-mirrors", action="store_true", help="update only generated V3 regions without rendering")
    args = parser.parse_args()
    try:
        manifest = json.loads((TOOL / "publication.json").read_text(encoding="utf-8"))
        publication = Publication(manifest)
        mirror_updates = {}
        for key in MOTTOS:
            path = repository_file(f"docs/02-characters/{key}.md")
            if updated := publication.narrative.mirror(key, path, args.sync_mirrors):
                mirror_updates[path] = updated
            print(f"[OK] V3 mirror {key}")
        for path, updated in mirror_updates.items():
            path.write_bytes(updated)
        if not args.check_mirrors and not args.sync_mirrors:
            build(args.output.resolve(), publication)
    except (OSError, ValueError) as error:
        sys.exit(f"Compendium: {error}")


if __name__ == "__main__":
    main()
