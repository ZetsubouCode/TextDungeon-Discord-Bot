[Compendium](../README.md) · [Developer’s Handbook](README.md)

*Appendix · Editorial standards*

# Documentation Guide

Enam volume *Official Game Compendium* memandu pembaca dari cerita ke desain. *Developer’s Handbook* membantu pengembang menemukan persetujuan, keputusan terbuka, dan syarat milestone. [D01–D09](decision-register.md#d01d09) mencatat pilihan pemilik yang mendasari susunan ini.

## Nusantara Dark Antiquarian

Gunakan bahasa visual arsip kerajaan dan jurnal ekspedisi, dengan ornamen geometris proyek serta papan konsep yang relevan. Unsur budaya dan atribusi motif perlu bersumber jelas.

| Token | Nilai | Pemakaian |
|---|---|---|
| Obsidian | `#191B1B` | Latar gelap pada aset mandiri |
| Earth | `#302C27` | Bidang sekunder |
| Antique Gold | `#B8A078` | Garis halus, bingkai, atau aksen |
| Parchment | `#E9DDC4` | Teks utama dalam ilustrasi berlatar gelap |
| Crimson | `#763F3E` | Aksen dramatis yang jarang dipakai |
| Raden | `#B99558` | Aksen editorial karakter |
| Indrayani | `#8770A2` | Aksen editorial karakter |
| Rastra | `#9B484D` | Aksen editorial karakter |
| Pandung | `#578A79` | Aksen editorial karakter |

Palet berlaku untuk aset editorial mandiri. Body mengikuti font sistem GitHub. Judul di SVG boleh menggunakan serif generik. Jaga kontras, gunakan label tekstual untuk status, dan baca bagan melalui padanan teks yang menyertainya. Aksen tokoh adalah metadata editorial. Palet dan tipografi game dibahas melalui [Art Direction](../06-art-and-design/art-direction.md).

Gunakan kembali [ornamen asli SVG](../../assets/branding/the-price-of-desire.svg) dari `assets/branding/` pada transisi utama, biasanya di tengah dengan lebar tampilan 340–480 px. Pertahankan file PNG pendamping dan warna asli kedua aset.

## Format GitHub dan navigasi

- Gunakan satu H1 per dokumen aktif, hierarki H2/H3, paragraf pendek, dan tabel untuk perbandingan atau rujukan. Letakkan penanda volume atau bab di dekat H1.
- Susunan bab yang bisa diadaptasi adalah navigasi atas, penanda volume, judul, pengantar atau epigraf, status relevan, isi utama, keputusan terbuka, dan navigasi bawah. Gunakan visual yang membantu membaca bab.
- Gunakan Markdown standar GitHub, dengan HTML dasar secukupnya untuk perataan, gambar, atau bagian lipat. Hindari CSS kustom, script, font eksternal, widget, dan tata letak yang bergantung pada browser tertentu.
- Tampilkan papan konsep secara utuh dengan lebar yang sesuai, biasanya 680–900 px, alt text yang spesifik, caption *Concept draft — not final production art*, dan tautan resolusi asli. Pertahankan file asli. Jika membuat turunan, beri nama dan label jelas.
- Gunakan hanya aset lokal milik proyek atau aset yang hak penggunaannya sudah jelas. SVG editorial harus ringan dan statis, dengan `viewBox`, judul atau deskripsi jika relevan, serta tanpa sumber daya eksternal.
- Berikan jalan kembali ke indeks volume atau Compendium. Tautkan bab sebelumnya dan berikutnya bila tersedia. Gunakan jalur relatif dengan garis miring maju, kapitalisasi yang tepat, enkode `%20` untuk spasi, dan anchor heading yang sudah diperiksa.

## Bahasa, status, dan spoiler

Gunakan prosa Indonesia yang alami. Pertahankan istilah game, judul, subtitle, kutipan, dan slogan yang sudah digunakan. Showcase pada README proyek boleh memberi pengantar singkat dan menjelaskan tahap pre-production secara akurat.

| Status | Arti |
|---|---|
| **Approved** / **Approved / Canon** | Pilihan eksplisit pemilik yang berlaku pada lingkup tertentu. |
| **Proposed** | Usulan desain untuk ditinjau. |
| **Exploratory** | Alternatif, contoh, atau bahan percobaan. |
| **TBC** | Pertanyaan atau detail yang belum diputuskan. |
| **Legacy** | Materi historis proyek terdahulu. |
| **Deprecated** | Pilihan lama yang sudah digantikan. |
| **Draft** | Kondisi aset atau dokumen, terpisah dari status keputusan. |

Letakkan peringatan spoiler sebelum pengungkapan atau tautan yang mengarah langsung ke identitas manifestasi akhir, hasil perjalanan, atau rahasia cerita yang secara khusus ditandai. Riwayat, konflik, motivasi, sumber kekuatan, dan antitesis yang tidak mengungkap hasil perjalanan termasuk bacaan utama. Bagian spoiler dapat diakses pembaca melalui tautan dan halaman publik.

## Standar narasi dan PDF

[D10–D15](decision-register.md#d10d15) melindungi prosa, kelengkapan bab, klasifikasi spoiler, dan kesinambungan canon.

- Keenam bagian Public Narrative V3 mempertahankan kata, tanda baca, kutipan, penekanan, dan urutan paragraf. Perubahan apa pun pada prosa yang dilindungi memerlukan persetujuan eksplisit. Narasi keempat protagonis telah disetujui; bagian dunia V3 yang belum difinalisasi tetap draf kandidat. Catat dugaan konflik untuk peninjauan sebelum menyunting naskah atau canon.
- Profil mempertahankan salinan turunan identitas dan cerita V3 di antara penanda `GENERATED V3`. Sunting prosa di sumber V3 setelah persetujuan, lalu jalankan sinkronisasi. Pertahankan fakta canon internal di profil pemilik topik, terpisah dari prosa publik; jangan menerbitkan ulang sebagai Deep Dive apabila sudah dilebur.
- Manifest PDF memilih bagian pembaca secara eksplisit. Bagian terpilih diterbitkan utuh dan paragraf baru ikut terbit. Pisahkan catatan administratif, teknis, historis, dan pengungkapan dari bagian tersebut pada batas heading yang jelas. Pertahankan semua pembatas fakta, usulan, dan perkara yang masih terbuka.
- Pagination mengikuti naskah. Periksa awal dan lanjutan profil, tabel, kutipan pendek, papan konsep, halaman peringatan, serta tautan internal. Bandingkan bagian naratif di HTML dan PDF dengan sumber, termasuk penekanan, slogan dan motto. Periksa juga kecocokan salinan turunan sebelum publikasi.

Dari root repositori, gunakan perintah berikut. Penyiapan dan proses build dijelaskan pada [panduan compiler](../../tools/compendium/README.md).

```sh
python tools/compendium/build.py --check-mirrors
python tools/compendium/build.py --sync-mirrors
```

`--check-mirrors` hanya membaca. `--sync-mirrors` hanya memperbarui isi daerah bertanda. Build PDF memeriksa drift dan berhenti jika salinan berbeda.

### Literary Character Biography

- Narrative merupakan biografi sastra yang informatif, mengalir, elegan, dan sedikit puitis; bukan cerpen, bukan daftar sifat. Gunakan narrative summary, direct/indirect characterization, hubungan sebab-akibat yang berdasar, serta simbolisme selektif.
- Fokus pada karakter: jangan mengulang peristiwa dunia yang sudah dijelaskan di Volume I. Percayai pembaca; hindari redundansi semantik, penjelasan kesimpulan yang sudah tersirat, dan pengulangan motivasi. Jangan membuat implikasi canon baru demi transisi atau kalimat dramatis. Simpan fakta implisit di referensi internal.
- Letakkan Beyond the Veil sebagai bacaan opsional di ujung Narrative, sebelum Gameplay. Markdown menggunakan details; PDF menggunakan tautan buka/lewati ke halaman spoiler terpisah dan kembali ke Gameplay, bukan kontrol collapse yang bergantung PDF reader. Pertahankan desain PDF yang ada. Keempat protagonis menggunakan format ini.
- **Balanced Exposition & Implication (Approved, 29 November 2026):** jelaskan langsung fakta, latar belakang, aturan dunia, dan hubungan sebab-akibat yang belum diketahui pembaca. Gunakan citraan konkret, tindakan, ekspresi, dan gestur untuk memperlihatkan keadaan, sifat dan emosi yang dapat disimpulkan pembaca. Hindari mengulang makna sebelum atau sesudah deskripsi yang efektif. Jangan memaksakan show, don't tell: konteks deskriptif dan simbolisme yang memperkaya makna tetap penting. Periksa setiap detail terhadap kronologi dan canon; jangan mengisi kekosongan dengan klaim baru tanpa persetujuan. Sesuaikan proporsi teknik dengan karakter. Contoh: hukum suksesi Raden dijelaskan langsung; keadaan tempat ritual dan reaksi Indrayani terhadap kabut memperlihatkan makna melalui deskripsi dan gestur, tanpa narator mendikte kesimpulan.
- Gameplay membahas pengalaman bermain dan membedakan arah yang telah disetujui dari gagasan Proposed atau TBC. Art & Character Design tetap tersedia.

## Struktur dan penamaan

Gunakan lowercase kebab-case untuk bab dan aset baru, serta awalan dua digit untuk urutan volume. Nama historis berkas legacy dipertahankan. Simpan materi aktif di `docs/`, aset identitas di `assets/branding/`, aset editorial baru di `assets/documentation/`, dan konsep di `assets/concept/`. Arsip Discord berada di `legacy/discord-bot/` dengan tata letak internal aslinya. `game/` disiapkan ketika ada pekerjaan standalone yang disetujui.

Saat memindahkan dokumen atau aset, petakan jalur lama dan baru terlebih dahulu. Pertahankan file sumber, gunakan nama tokoh setelah identitas diverifikasi, dan perbarui seluruh rujukan. Bab baru harus memiliki materi untuk dibaca dan sumber otoritatif yang jelas. Cantumkan topik terencana sebagai teks di indeks sampai babnya siap.

## Kepemilikan topik

Keputusan eksplisit terbaru pemilik adalah otoritas tertinggi. Bab pemilik memuat aturan lengkap. Dokumen lain dapat menyajikan sintesis bertaut sumber atau salinan turunan yang diverifikasi dari sumber tunggal. Jika dua instruksi berselisih dan urutannya belum pasti, pertahankan keduanya dan catat konflik sebagai TBC.

> **Peringatan spoiler:** Tabel merujuk ke dokumen yang dapat memuat detail cerita internal.

| Topik | Sumber otoritatif | Pemakaian di tempat lain |
|---|---|---|
| Aturan dunia, kronologi, ontologi manifestasi, antitesis, resolusi | [Narrative Bible](../01-world/narrative-bible.md) | Ringkasan dengan rujukan ke bagian relevan. |
| Biografi, motif, kekuatan, fakta per tokoh | [Profil karakter](../02-characters/README.md) | Bible memuat sintesis lintas karakter dan merujuk profil. |
| Prosa cerita publik, slogan aktif, judul dan motto V3 | [Public Narrative](../01-world/public-narrative.md) | Profil memuat salinan turunan verbatim. PDF mengambil langsung dari V3. README proyek memberi pengantar ringkas. |
| Identitas game, pilar, G01–G12 | [Game Identity](../03-arsenal/game-identity.md) | Register memberi indeks, alasan, dan riwayat. |
| Loop, progresi, hadiah, dan kebijakan replay | [Core Gameplay](../03-arsenal/core-gameplay.md) | Game Identity merangkum landasannya. |
| Echo System, matriks Influence, Remnants, Discovery, lifecycle dan batas lintas run | [Echo System](../03-arsenal/echo-system.md) | Core Gameplay memberi ringkasan; Register mengindeks persetujuan; canon antitesis tetap di Narrative Bible. |
| Konsep rute | [Fogbound Paths](../05-dungeon/fogbound-paths.md) | Core Gameplay menautkan pembahasan rute. |
| Canon tiga stage dan implikasi desain | [Narrative Bible](../01-world/narrative-bible.md#72-perkembangan-tiga-stage-arah-naratif-disetujui) untuk canon · [Stage Design](../05-dungeon/stage-design.md) untuk implikasi | Indeks meringkas perkembangan. |
| Detail papan konsep serta arah seni bersama | [Profil karakter](../02-characters/README.md) dan [Art Direction](../06-art-and-design/art-direction.md) | README dan indeks memberi tautan pratinjau. |
| Sistem visual dokumentasi | [Documentation Guide](#nusantara-dark-antiquarian) | [Visual Identity](../06-art-and-design/visual-identity.md) menjelaskan perbedaannya dengan seni game. |
| Riwayat dan alasan persetujuan | [Decision Register](decision-register.md) | Bab pemilik berisi detail aturan. |
| Pertanyaan yang belum diputuskan | [Open Decisions](open-decisions.md) | Bab terkait menautkan ID atau bagian yang memuatnya. |
| Milestone dan status proyek | [Roadmap](roadmap.md) | README merangkum posisi terkini. |

## Alur revisi

1. Bahas alternatif dan trade-off sebagai **Exploratory** atau **Proposed**.
2. Dapatkan persetujuan eksplisit pemilik sebelum memberi status **Approved**.
3. Perbarui bab pemilik dan [Decision Register](decision-register.md#format-entri). Pertahankan ID, tulis tanggal persetujuan jika diketahui, dan catat dampak atau dependensi. Sinkronkan [Open Decisions](open-decisions.md) dan [Roadmap](roadmap.md) jika terdampak.
4. Periksa akibat lintas cerita, gameplay, aset, arsitektur, dan dokumentasi. Tautkan bab yang terdampak agar aturan tetap berada di sumbernya.
5. Periksa tautan, cakupan publikasi, dan konsistensi secara proporsional. Regenerasi salinan turunan bila sumbernya berubah dengan persetujuan. Bila ada pemindahan, cek inventaris, jalur rujukan, dan integritas file. Simpan materi yang digantikan sebagai **Deprecated** atau **Legacy** dengan konteks.
6. Mulai implementasi hanya setelah mendapat otorisasi eksplisit.

---

[Sebelumnya · Roadmap](roadmap.md) · [Handbook](README.md) · [Compendium](../README.md)
