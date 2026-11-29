[Compendium](../README.md) · [Developer’s Handbook](README.md)

*Appendix · Approved decisions*

# Decision Register

Register ini mencatat persetujuan dan alasannya. Rincian berlaku dari bab yang memiliki topik tersebut dan mengikuti keputusan eksplisit terbaru pemilik proyek. Kolom keputusan merangkum pilihan yang dibuat pada tanggal di atas masing-masing tabel.

## G01–G12

**Approved · Keputusan pemilik proyek, 28 November 2026.** [Game Identity · G01–G12](../03-arsenal/game-identity.md#g01g12) menetapkan fondasi gameplay. Tautan per entri menunjuk bagian fondasi atau pembahasan terkait.

| ID | Keputusan | Alasan | Rujukan |
|---|---|---|---|
| G01 | Turn-based Arsenal Roguelite | Pemain punya waktu membaca situasi, dan pilihan senjata mendukung kedalaman strategi serta replay dalam lingkup produksi solo. | [Game Identity](../03-arsenal/game-identity.md#g01g12) |
| G02 | Empat pilar gameplay | Menghubungkan penguasaan senjata, harga, dan reaksi dungeon dengan keputusan yang terus berubah. | [Empat pilar](../03-arsenal/game-identity.md#empat-pilar) |
| G03 | Fogbound Paths (hybrid) | Menjaga perencanaan rute yang bercabang sambil mempertahankan ketidakpastian kabut. | [Fogbound Paths](../05-dungeon/fogbound-paths.md) |
| G04 | Target run 40–60 menit | Memberi ruang bagi perkembangan build dan peralihan dari konflik regional ke personal. | [Target dan pacing](../03-arsenal/core-gameplay.md#replay-ketidakpastian-dan-durasi) |
| G05 | Senjata aktif dengan beberapa aksi | Setiap senjata memberi tindakan yang dapat dipelajari dan dipakai lagi saat konteksnya tepat. | [Senjata aktif](../03-arsenal/core-gameplay.md#senjata-aktif-dan-pertumbuhan-arsenal) |
| G06 | Progresi hybrid berpenekanan horizontal | Opsi dan sinergi mempertahankan nilai keputusan sepanjang run sambil mengizinkan pertumbuhan daya. | [Pertumbuhan arsenal](../03-arsenal/core-gameplay.md#senjata-aktif-dan-pertumbuhan-arsenal) |
| G07 | Selective rewards | Hadiah menciptakan biaya peluang dan membantu build berkembang sesuai kebutuhan run. | [Hadiah](../03-arsenal/core-gameplay.md#hadiah-dan-perkembangan-antar-run) |
| G08 | Harga khusus per karakter | Konsekuensi yang berbeda membawa hasrat masing-masing karakter ke pilihan pemain. | [Harga karakter](../03-arsenal/core-gameplay.md#harga-yang-berbeda-untuk-setiap-karakter) |
| G09 | Content & knowledge unlock | Pengalaman antar-run memperluas pengetahuan dan pilihan yang tersedia tanpa grinding statistik permanen. | [Perkembangan antar-run](../03-arsenal/core-gameplay.md#hadiah-dan-perkembangan-antar-run) |
| G10 | Perjalanan independen tanpa time loop | Replay memberi ruang bagi kemungkinan lain tanpa menetapkan protagonis atau ending universal. | [Replay](../03-arsenal/core-gameplay.md#replay-ketidakpastian-dan-durasi) |
| G11 | Randomness terutama di encounter, hadiah, dan build | Ketidakpastian menjaga variasi, sementara aturan combat yang terbaca mendukung perencanaan. | [Ketidakpastian](../03-arsenal/core-gameplay.md#replay-ketidakpastian-dan-durasi) |
| G12 | Prototipe satu karakter, combat-first | Interaksi terpenting dapat diuji sebelum produksi empat karakter lengkap. | [Prototipe combat-first](../03-arsenal/core-gameplay.md#prototipe-combat-first) |

## Echo System

**Approved Game Design · Keputusan pemilik proyek, 28 November 2026.** Konsolidasi Round 1–3 beserta G1–G10 disetujui tanpa pengecualian. Gunakan namespace ECHO agar tidak bertabrakan dengan G01–G12; tidak ada perubahan substansi persetujuan. Sumber aturan lengkap: [Echo System](../03-arsenal/echo-system.md). G09, G10 dan G12 sebelumnya tetap berlaku.

| ID asal | Keputusan yang dikonsolidasikan |
|---|---|
| A1 C+A; A2 G (dibatasi klarifikasi); A3 A+E | Independent parallel journeys; tidak berpapasan, interaksi melalui dampak dan peninggalan; keterhubungan antar-run abstraksi gameplay. Klarifikasi pemilik menggantikan usulan interaksi fisik, party dan duel. |
| B1 E; B2 B; B3 C; B4 C,A,B,F,G,K,J,E; B5 E | Pengaruh multifaset, terarah, berbobot dan kontekstual; bentuk stat, conditional, resource, encounter, narrative, ability unik sementara dan world modifier. Tidak otomatis menyetujui Soul Inheritance, starting equipment atau psychological trait independen. |
| C1 H; C2 G; C3 C; C4 D+E; C5 F; C6 C | Hasil, pencapaian personal dan keputusan; efek sementara vs unlock persisten, stacking terbatas, mandatory/optional dan solusi di dungeon, anti-farming dan progressive discovery. |
| D1 C,F,I,B,A | Lore berfungsi, memahami karakter melalui gameplay, signature mechanic, variasi dan insentif mencoba roster. |
| E1 D; E2 D; E3 D; E4 E; E5 D | Influence, Remnants, Discovery; primer asimetris; Remnant disengaja/otomatis; aktivasi dan konsumsi menurut jenis. |
| E6 E; E7 E; E8 D; E9 C; E10 D | Konsumsi berdasarkan penggunaan atau penyelesaian; primer hingga Major, sekunder hingga Moderate; standar dengan solusi; self-Remnant boleh, self-Influence tidak; abstraksi gameplay dengan representasi naratif. |
| F1 A; F2 B; F3 B; F4 C+D | Siklus Raden → Pandung → Indrayani → Rastra → Raden; Triumph, Adversity, Conviction; dua slot global Remnant; muncul kontekstual dan peluang pencarian rute. |
| F5 D; F6 D+E; F7 D; F8 E | Discovery pengetahuan/konten/variasi tanpa statistik permanen; retensi, penanganan dan penggantian Influence; transparansi efek aktif tanpa spoiler; challenge, storytelling dan filosofi karakter. |

| ID | Keputusan | Alasan / dependensi |
|---|---|---|
| ECHO-G01 | Milestone Qualification | Progres bermakna menentukan kelayakan; kekalahan dini/abandon tidak menghasilkan Influence. Ambang TBC. |
| ECHO-G02 | Negative Influence Protection | Solusi realistis tidak sepenuhnya RNG dan fallback tanpa hadiah kekalahan atau kewajiban memainkan sumber. |
| ECHO-G03 | Opportunity Rejection | Penolakan eksplisit mengonsumsi kesempatan; event yang tidak ditemukan belum mengonsumsinya. |
| ECHO-G04 | Conflict Resolution | Primer diprioritaskan jika aturan tidak kompatibel; efek numerik dibatasi balancing. |
| ECHO-G05 | Remnant Persistence | Peninggalan sah dapat bertahan setelah kalah, tanpa duplikasi, pembatalan biaya atau farming. |
| ECHO-G06 | Persistent State Integrity | Mutasi state tepat sekali untuk tindakan sah; save/resume tidak mengulang reward. |
| ECHO-G07 | Generation Coverage | Nol hingga tiga Influence kontekstual; maksimal satu per penerima dari sumber yang sama. |
| ECHO-G08 | Active Run Snapshot | Snapshot saat mulai, dipertahankan ketika resume; satu active run per profil untuk fondasi awal. |
| ECHO-G09 | Component Independence | Influence dan Remnant dapat berasal dari tindakan sama, tetapi fungsi berbeda. |
| ECHO-G10 | Canon Integrity | Antar-run merupakan abstraksi gameplay, bukan kronologi literal atau canon baru. |

Tidak ada angka balancing, ability, event spesifik, ending, aset atau implementasi Godot yang disetujui melalui keputusan ini. Combat-first tetap mendahului prototipe Echo. [Backlog Echo](open-decisions.md#10-echo-system) melacak detail yang masih terbuka. 

## D01–D09

**Approved · Keputusan pemilik proyek, 28 November 2026.** Penerapan dan prosedur dirawat di [Documentation Guide](documentation-guide.md).

| ID | Keputusan | Alasan | Rujukan |
|---|---|---|---|
| D01 | Official Game Compendium + Developer’s Handbook | Pembaca mendapat pengalaman menjelajah game dan pengembang mendapat rujukan yang bisa ditelusuri. | [Compendium](../README.md) · [Handbook](README.md) |
| D02 | Nusantara Dark Antiquarian | Nuansa arsip kerajaan dan jurnal ekspedisi mengikat tema, ornamen, dan ilustrasi. | [Identitas editorial](documentation-guide.md#nusantara-dark-antiquarian) |
| D03 | Enam volume dan satu Handbook | Urutan baca jelas dengan ruang bagi materi yang berkembang. | [Daftar isi](../README.md#daftar-isi) |
| D04 | Illustrated GitHub Markdown first | Markdown dan aset lokal bisa dibaca langsung dari repositori. | [Format GitHub](documentation-guide.md#format-github-dan-navigasi) |
| D05 | Showcase README, spoiler-light, status akurat | Pengunjung dapat memahami arah proyek sebelum masuk dokumen internal. | [README](../../README.md) · [Bahasa, status, dan spoiler](documentation-guide.md#bahasa-status-dan-spoiler) |
| D06 | Prosa utama Indonesia, istilah game dan subtitle Inggris | Bahasa penjelasan selaras dengan narasi dan istilah desain yang dipakai proyek. | [Standar bahasa](documentation-guide.md#bahasa-status-dan-spoiler) |
| D07 | Pengelompokan docs, assets, game, dan legacy | Jalur pengembangan mendatang, dokumentasi, visual, dan proyek Discord terbaca pada tempat masing-masing. | [Struktur dan penamaan](documentation-guide.md#struktur-dan-penamaan) |
| D08 | Digital Compendium dan PDF artbook sebagai kemungkinan jangka panjang | Format publikasi dapat ditinjau kembali saat konten dan aset cukup matang. | [Roadmap](roadmap.md) |
| D09 | Satu sumber kebenaran, register, dan pemeriksaan konsistensi | Kepemilikan topik dan riwayat keputusan mengurangi aturan rangkap dan perubahan tanpa persetujuan. | [Kepemilikan topik](documentation-guide.md#kepemilikan-topik) · [Alur revisi](documentation-guide.md#alur-revisi) |

## D10–D15

**Approved · Keputusan pemilik proyek, 28 November 2026.** Keputusan ini berlaku untuk profil yang ada, edisi PDF, dan bab berikutnya.

| ID | Prinsip | Kebijakan |
|---|---|---|
| D10 | Narrative Integrity | Perubahan, pemotongan, atau peringkasan prosa naratif memerlukan persetujuan eksplisit. Pertahankan urutan, nuansa, dan hubungan sebab akibat. |
| D11 | Content Completeness | Profil menampilkan cerita lengkap, konteks canon, konflik, kekuatan, dan papan konsep sehingga dapat dibaca mandiri. |
| D12 | Publication Fidelity | PDF menerbitkan bagian pembaca secara utuh. Materi administratif, teknis, dan arsip internal tetap berada di sumbernya. |
| D13 | Spoiler Classification | Riwayat, motif, dan konflik masuk bacaan utama. Identitas lawan terakhir dan hasil perjalanan ditempatkan setelah peringatan spoiler. |
| D14 | Content-first Layout | Pagination mengikuti panjang naskah. Jaga keterbacaan tanpa pemotongan lore atau pemaksaan profil menjadi satu halaman. |
| D15 | No Silent Retcons | Perubahan makna canon memerlukan persetujuan eksplisit. Pertahankan ketidakpastian, konteks, dan status setiap klaim. |

Prosedur pelaksanaan ada pada [Standar narasi dan PDF](documentation-guide.md#standar-narasi-dan-pdf).

## N01–N23 · Penyajian karakter

**Approved · 29 November 2026.** Narasi dan gameplay dipisahkan berdasarkan perspektif pembaca; Story dan Deep Dive dilebur melalui penyuntingan, bukan concatenation otomatis. Public Narrative menjadi sumber prosa yang dilindungi. Pertahankan substansi canon, gaya biografi sastra yang informatif dan sedikit puitis, nuansa karakter, narasi yang tidak dibatasi panjang artifisial, dan desain visual PDF. Gameplay yang belum disetujui tetap Proposed; catatan internal tetap tersedia. Gunakan narrative summary, direct dan indirect characterization secara seimbang, hindari dramatisasi dan repetisi antarvolume, hormati persepsi subjektif karakter, dan tempatkan Beyond the Veil di akhir Narrative sebagai bacaan opsional.

**Raden Mandala · Approved:** redaksi Iteration II dengan tiga kalimat yang ditolak dihapus, paragraf penolakan dan masuk diam-diam direvisi sesuai persetujuan terakhir, serta paragraf tentang mahkota sebagai hadiah dihapus. Lingkungan istana tidak mempercayainya; kakaknya masih peduli dengan tulus. Raden memiliki kemampuan spiritual baik tetapi naif dan petty dalam cara menilai pengakuan dan suksesi. Tidak mendaftar dan tidak mengejar hadiah tetap canon. [Sumber prosa](../01-world/public-narrative.md#raden-mandala) · [Profil dan fakta internal](../02-characters/raden-mandala.md).

Prinsip editorial yang ditegaskan pemilik: hindari penjelasan berlebihan dan hubungan sebab-akibat tanpa dasar; berikan ruang bagi pembaca untuk memahami implikasi sendiri. Paragraf perlu mengembangkan konteks, bukan mengulang motivasi. Fakta internal tidak harus semuanya disebut eksplisit di prosa publik. N24–N33 merupakan usulan penomoran/formalisasi prinsip tersebut, bukan persetujuan terpisah terhadap tiap ID.

**Indrayani · Approved (29 November 2026):** Iteration VI dengan koreksi akhir tentang peningkatan laporan orang hilang, penyelidikan, dan pengungkapan tempat ritual. Ia adalah praktisi paling dihormati di Jayawijaya; pujian membentuk god complex dan hasrat mencapai derajat ketuhanan. Ritual berulang dan pembantaian disengaja, bukan kecelakaan; reputasi dimanfaatkan untuk memperoleh korban. Lokasi dan kondisi tempat ritual mengikuti prosa final, tanpa indikator kesegaran jasad. Reaksi terhadap kabut ditampilkan melalui gestur. Beyond the Veil disetujui tanpa perubahan hasil akhir canon. [Sumber prosa](../01-world/public-narrative.md#indrayani) · [Profil dan fakta internal](../02-characters/indrayani.md).

**Balanced Exposition & Implication · Approved:** pemilik menegaskan keseimbangan penjelasan langsung, deskripsi konkret, gestur, subteks, simbolisme, dan kepercayaan terhadap pembaca. Pertahankan konteks yang bermakna; hilangkan interpretasi yang mendikte penilaian atau mengulang kesimpulan yang sudah tersampaikan. Pedoman permanen ada di [Documentation Guide](documentation-guide.md#literary-character-biography). N34–N43 merupakan rumusan editorial prinsip tersebut, bukan canon peristiwa baru.

**Rastra · Approved (29 November 2026):** Iteration V dengan jembatan penutup terakhir (panggilan pertolongan palsu dan radio yang tidak menyala). The Mark berasal dari manifestasi luapan emosi dalam kabut, memberi kemampuan menyerang esensi spiritual dan regenerasi, dengan corruption yang mengganggu persepsi. Luka tusuk dan kepungan mendorong pelarian; kesaksian yang terganggu dan tanda menjadi dasar tuduhan yang tidak terbukti. Motif kembali adalah penebusan dan sugesti palsu, bukan sayembara atau balas dendam. Nasib objektif anggota yang hilang serta mekanisme persis tanda tetap TBC. [Sumber prosa](../01-world/public-narrative.md#rastra-sewakotma) · [Profil dan fakta internal](../02-characters/rastra-sewakotma.md).

**Pandung · Approved (29 November 2026):** Iteration VIII. Masa kecil dalam kemiskinan, kontras rasa syukur orang tua dan kemarahan Pandung kepada Tuhan, pencurian makanan semasa kedua orang tua hidup, pengembalian makanan dan pemukulan ayah, hilangnya kemampuan bekerja dan kematian kedua orang tua secara bertahap. Ibu menyerahkan liontin menjelang kematian; Pandung tumbuh mati rasa terhadap kejahatan tetapi tetap terikat kepada keluarga. Papan pengumuman mengarahkannya ke pos, praktisi mengenali energi liontin, dan Pandung mengetahui daya sebelum mendaftar. Pendaftaran tetap canon internal. Beyond the Veil memperlihatkan penghakiman diri, bukan arwah asli. [Sumber prosa](../01-world/public-narrative.md#pandung-cora) · [Profil dan fakta internal](../02-characters/pandung-cora.md).

Keempat narasi karakter telah disetujui. Tidak ada perubahan mekanik gameplay atau ending melalui persetujuan narasi ini.

## Canon naratif yang diwarisi

> **Peringatan spoiler:** Bagian ini merujuk pada keputusan dunia, manifestasi akhir, dan resolusi karakter.

Keputusan berikut berstatus **Approved / Canon** dalam Narrative Bible dan profil terkait. Sumber awal tidak mencatat tanggal atau ID persetujuan tersendiri. ID W/R/I/S/P/C/M/B/E yang sudah ada tetap mengidentifikasi pertanyaan dalam [Open Decisions](open-decisions.md).

| Keputusan yang sudah berlaku | Alasan atau fungsi naratif | Sumber |
|---|---|---|
| Persekutuan kerajaan modern, Mandala Raya, LAPAN, dan urutan respons resmi | Menjaga kewenangan, pengetahuan, dan tindakan tiap lembaga konsisten pada setiap tahap eskalasi. | [Worldbuilding](../01-world/narrative-bible.md#3-worldbuilding) · [Kronologi](../01-world/narrative-bible.md#4-kronologi-internal-approved) |
| Hukum interaksi spiritual dan sayembara dalam kuasa takhta | Menjelaskan keterbatasan persenjataan biasa serta motif dan risiko peserta. | [Hukum spiritual](../01-world/narrative-bible.md#33-hukum-interaksi-spiritual-approved) · [Sayembara](../01-world/narrative-bible.md#34-respons-kerajaan-dan-sayembara-approved) |
| Empat motivasi, asal kekuatan, dan hubungan dengan sayembara | Menjaga alasan masuk dungeon sesuai pengetahuan masing-masing tokoh dan mempertahankan antitesis. | [Profil](../02-characters/README.md) · [Antitesis](../01-world/narrative-bible.md#6-antitesis-karakter) |
| Manifestasi kolektif menuju personal, batas kabut, dan boss personal | Menghubungkan kedalaman perjalanan dengan konflik karakter dan membatasi apa yang dapat dibuktikan dari persepsi mereka. | [Manifestasi](../01-world/narrative-bible.md#7-the-manifestation) |
| Sumber bersama setelah boss, dengan resolusi dasar Indrayani sudah disetujui | Memisahkan kemenangan combat dari penyelesaian anomali dan memberi ruang bagi hasil rute yang berbeda. | [Resolusi](../01-world/narrative-bible.md#8-resolusi-naratif) |

## Riwayat dan supersession

- **Deprecated.** Rekomendasi compact run 20–35 menit, termasuk contoh sekitar 30 menit, digantikan G04.
- **Legacy.** [Dokumentasi Discord](../../legacy/discord-bot/README.md) menyimpan cerita dan mekanik terdahulu. [Narrative Bible](../01-world/narrative-bible.md#10-gameplay-boundary-dan-legacy) mencatat konsep yang sudah diganti.
- **Exploratory.** Gagasan combat terdahulu, termasuk AP, efek swap, passive, atau angka prototipe, menunggu pembahasan dan persetujuan mekanik. [Open Decisions](open-decisions.md#5-gameplay) mencatat rinciannya.

## Combat Foundation — Round 1

**Approved parsial · Keputusan pemilik proyek, 29 November 2026.** [Core Gameplay · Combat Foundation](../03-arsenal/core-gameplay.md#combat-foundation--round-1) adalah sumber aturan. Namespace COMBAT-A mempertahankan nomor pertanyaan pembahasan dan menghindari benturan dengan ID lama.

| ID | Pilihan | Keputusan dan batas |
|---|---|---|
| COMBAT-A2 | A | Player–Enemy Phase; detail urutan dan timing tetap TBC. |
| COMBAT-A3 | B | Hanya aksi senjata aktif; aturan swap dan aksi non-senjata tetap TBC. |
| COMBAT-A6 | F | Hybrid Defense dengan pertahanan dasar; metode spesifik dan nilainya tetap TBC. |
| COMBAT-A9 | E | Encounter tunggal/jamak, targeting individual dan AoE; posisi terbatas bila perlu, tanpa menetapkan grid atau kapasitas. |

COMBAT-A1, A4, A5, A7 dan A8 belum dijawab dan tetap TBC. G01–G12 tidak digantikan. Tidak ada approval untuk angka dan contoh kemampuan sandbox. Tidak ada perubahan lore, Echo System atau otorisasi implementasi Godot.

## Format entri

Catat **ID, judul, status, tanggal jika diketahui, keputusan, alasan, konsekuensi atau dependensi, sumber otoritatif,** dan **keputusan yang digantikan** jika ada. Pertahankan ID lama saat menandai keputusan yang telah digantikan.

---

[Handbook](README.md) · [Berikutnya · Open Decisions](open-decisions.md)
