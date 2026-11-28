"""Protected V3 sections, profile mirrors, and pre-pagination coverage checks."""

import re
from collections import Counter

from markdown_it import MarkdownIt
from tinyhtml5.parser import HTMLParser


SOURCE = "docs/01-world/public-narrative.md"
SECTIONS = {
    "calamity": "The Calamity of Kalimantan",
    "raden-mandala": "Raden Mandala",
    "indrayani": "Indrayani",
    "rastra-sewakotma": "Rastra Sewakotma",
    "pandung-cora": "Pandung Cora",
    "closing": "The Price of Desire",
}
# V3 has no markup distinguishing the motto from a new italic story paragraph.
MOTTOS = {
    "raden-mandala": "Heir to the light. Prisoner of the shadow.",
    "indrayani": "Knowledge without restraint. Ambition without end.",
    "rastra-sewakotma": "A soldier without a kingdom. A duty without an end.",
    "pandung-cora": "A stolen livelihood. An inherited hope.",
}
MARKDOWN = MarkdownIt("commonmark")
ORNAMENT = "../../assets/branding/the-price-of-desire.svg"
INDEX_LINKS = ["README.md", "../02-characters/README.md"]


def fragment(html):
    return HTMLParser(namespace_html_elements=False).parse_fragment(html)


def decorative(node):
    if node.tag == "hr":
        return True
    if node.tag != "p" or (node.text or "").strip():
        return False
    if len(node) == 1 and node[0].tag == "img":
        return node[0].get("src") == ORNAMENT and not (node[0].tail or "").strip()
    return (
        [child.get("href") for child in node] == INDEX_LINKS
        and all(child.tag == "a" for child in node)
        and (node[0].tail or "").strip() == "·"
        and not (node[1].tail or "").strip()
    )


def signature(node):
    """Record block boundaries, visible text, emphasis and hard line breaks."""
    # Link destinations and neutral wrappers can change at publication time.
    tag = "" if node.tag in {"a", "span"} else node.tag
    content = (node.text or "") + "".join(signature(child) + (child.tail or "") for child in node)
    if not tag:
        return content
    if tag == "br":
        return "<br>"
    normalized = re.sub(r"\s+", " ", content).strip()
    return f"<{tag}>{normalized}</{tag}>"


class Narrative:
    def __init__(self, source):
        self.raw = {}
        self.expected = {}
        lines = source.splitlines()
        tokens = MARKDOWN.parse(source)
        headings = [(token.map[0], tokens[i + 1].content) for i, token in enumerate(tokens)
                    if token.type == "heading_open" and token.tag == "h2"]
        for key, title in SECTIONS.items():
            matches = [i for i, (_, text) in enumerate(headings) if text == title]
            if len(matches) != 1:
                raise ValueError(f"{SOURCE}: expected one protected section {title!r}")
            index = matches[0]
            start = headings[index][0] + 1
            end = headings[index + 1][0] if index + 1 < len(headings) else len(lines)
            raw = "\n".join(lines[start:end])
            self.raw[key] = raw
            # Parse the entire source section independently of the block selection used for rendering.
            nodes = [node for node in fragment(MARKDOWN.render(raw)) if not decorative(node)]
            if key in MOTTOS:
                if (len(nodes) < 4 or nodes[0].tag != "p" or [child.tag for child in nodes[0]] != ["em", "br", "strong"]
                        or nodes[1].tag != "blockquote"):
                    raise ValueError(f"{SOURCE}: ambiguous title, desire or quotation in {title}")
                self.motto_index(key, nodes[2:])
            elif key == "calamity" and sum(node.tag == "blockquote" for node in nodes) != 1:
                raise ValueError(f"{SOURCE}: expected one royal decree")
            if not nodes:
                raise ValueError(f"{SOURCE}: empty protected section {title}")
            self.expected[key] = nodes

    @staticmethod
    def motto_index(key, nodes):
        expected = f"<p><em>{MOTTOS[key]}</em></p>"
        matches = [i for i, node in enumerate(nodes) if signature(node) == expected]
        if len(matches) != 1:
            raise ValueError(f"{SOURCE}: expected one approved motto in {SECTIONS[key]}")
        return matches[0]

    def blocks(self, key):
        raw = self.raw[key]
        lines = raw.splitlines()
        blocks = []
        for token in MARKDOWN.parse(raw):
            if token.level != 0 or not token.map:
                continue
            start, end = token.map
            block = "\n".join(lines[start:end])
            nodes = fragment(MARKDOWN.render(block))
            if len(nodes) == 1 and decorative(nodes[0]):
                continue
            blocks.append(block)
        return blocks

    def mirror(self, key, path, sync):
        original = path.read_bytes().decode("utf-8")
        eol = "\r\n" if "\r\n" in original else "\n"
        blocks = self.blocks(key)
        regions = []
        for role, content in (("identity", blocks[:2]), ("story", blocks[2:])):
            begin = f"<!-- BEGIN GENERATED V3: {key} {role} -->"
            end = f"<!-- END GENERATED V3: {key} {role} -->"
            if original.count(begin) != 1 or original.count(end) != 1:
                raise ValueError(f"{path.name}: expected one generated {role} region for {key}")
            first, last = original.index(begin) + len(begin), original.index(end)
            if first >= last or not original[first:last].startswith(eol) or not original[first:last].endswith(eol):
                raise ValueError(f"{path.name}: invalid generated {role} boundaries for {key}")
            expected = eol * 2 + "\n\n".join(content).replace("\n", eol) + eol * 2
            if not sync and original[first:last] != expected:
                raise ValueError(f"{path.name}: V3 {role} mirror drift. Run --sync-mirrors and review the diff.")
            regions.append((first, last, expected))
        identity, story = regions
        if identity[1] >= story[0]:
            raise ValueError(f"{path.name}: generated V3 regions overlap or are out of order")
        updated = original
        for first, last, expected in reversed(regions):
            updated = updated[:first] + expected + updated[last:]
        return updated.encode("utf-8") if sync and updated != original else None

    def check_html(self, tree):
        scopes = [node for node in tree.iter() if "data-v3" in node.attrib]
        if Counter(node.get("data-v3") for node in scopes) != Counter(SECTIONS.keys()):
            raise ValueError(f"{SOURCE}: each protected section must appear exactly once in rendered HTML")
        parent = {child: node for node in tree.iter() for child in node}
        seen_characters = Counter()
        for scope in scopes:
            key = scope.get("data-v3")
            title = SECTIONS[key]
            volume = "characters" if key in MOTTOS else "world"
            container = parent[scope]
            if key == "closing":
                preceding = list(container)[:list(container).index(scope)]
                in_place = container.tag == "body" and any(node.get("id") == "beyond" for node in preceding)
            else:
                in_place = container.get("id") == volume
            if scope.get("id") != key or not in_place:
                raise ValueError(f"{SOURCE}: {title} is outside its reader-facing location")
            roles = {role: [node for node in scope if node.get("data-v3-role") == role]
                     for role in ("title", "identity", "story")}
            if any(len(nodes) != (0 if role == "identity" and key not in MOTTOS else 1)
                   for role, nodes in roles.items()):
                raise ValueError(f"{SOURCE}: {title} has missing or duplicate rendered V3 components")
            if "".join(roles["title"][0].itertext()) != title:
                raise ValueError(f"{SOURCE}: changed protected title in {title}")
            identity = list(roles["identity"][0]) if key in MOTTOS else []
            actual = identity + list(roles["story"][0])
            expected = self.expected[key]
            for index in range(max(len(actual), len(expected))):
                if index >= min(len(actual), len(expected)) or signature(actual[index]) != signature(expected[index]):
                    raise ValueError(f"{SOURCE}: {title}, protected block {index + 1} differs in rendered HTML")
            if key in MOTTOS:
                seen_characters.update(signature(node) for node in expected)
            print(f"[OK] V3 {title}: {len(expected) - 3 if key in MOTTOS else len(expected)} body blocks")
        actual_signatures = Counter(signature(node) for node in tree.iter() if node.tag in {"p", "blockquote"})
        for node_signature, count in seen_characters.items():
            if actual_signatures[node_signature] != count:
                raise ValueError(f"{SOURCE}: duplicated or missing protected prose {node_signature[:85]!r}")
