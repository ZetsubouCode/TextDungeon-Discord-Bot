[Compendium](../README.md) · [Volume III](README.md)

*Volume III · The Arsenal · Chapter II*

# Core Gameplay

Fondasi ini mengikuti [arah desain yang disetujui](game-identity.md). Contoh dan gagasan untuk combat masih berupa eksplorasi. Fondasi giliran Player–Enemy Phase telah disetujui sebagian; detail giliran dan kumpulan hadiah masih terbuka. Fondasi retensi antar-run melalui [Echo System](echo-system.md) sudah disetujui; detail penyimpanan tetap TBC.

## Tiga skala keputusan

| Skala | Alur konsep | Yang dipelajari pemain |
|---|---|---|
| Turn | Baca situasi → pilih aksi → selesaikan aksi | Kapan memakai satu aksi dan apa yang perlu disiapkan sesudahnya. |
| Encounter | Hadapi combat atau event → pilih hadiah bila tersedia → sesuaikan arsenal | Fungsi apa yang sudah tercakup dan apa yang masih dibutuhkan. |
| Run | Pilih karakter → masuki kabut → tempuh perjalanan → resolusi atau kalah → bawa pemahaman dan buka konten sesuai aturan kelak | Bagaimana informasi rute dan pengalaman sebelumnya membuka strategi baru. |

<p align="center"><img src="../../assets/documentation/diagrams/core-loop.svg" width="700" alt="Diagram konsep tiga loop, dari giliran ke encounter hingga run. Padanan teks terdapat pada tabel dan alur di bawah."></p>

**Alur konseptual.** Dari pintu masuk, pemain mempertimbangkan rute melalui [Fogbound Paths](../05-dungeon/fogbound-paths.md). Combat dan event dapat membuka pilihan berbeda. Bila ada hadiah, pemain mempertimbangkannya sebelum beradaptasi dan turun lebih dalam. Kekalahan mengakhiri upaya yang sedang berjalan. Run yang berhasil mencapai resolusi perjalanan karakter pilihan. Posisi hadiah, urutan event, dan detail transisi tetap terbuka.

## Senjata aktif dan pertumbuhan arsenal

Senjata yang tengah digunakan menyediakan beberapa aksi yang bisa dipakai berkali-kali sesuai aturan yang kelak ditetapkan. Deckbuilding umumnya membentuk opsi giliran dari perolehan dan penarikan kartu. Dalam arsenal Nusantara Dungeon, dasar pilihan adalah tindakan yang disediakan senjata aktif dan peran senjata lain yang bisa diakses lewat swap. Swap direncanakan sebagai pilihan strategis. [Waktu, biaya, efek, dan batas swap masih terbuka](../handbook/open-decisions.md#5-gameplay).

Progresi dalam run bersifat hybrid dengan penekanan horizontal. Pemain menambah fungsi, kombinasi, dan respons terhadap situasi baru, dengan ruang untuk pertumbuhan daya yang terukur. Menjaga senjata awal relevan pada situasi tertentu adalah sasaran balancing, dengan hasil yang baru bisa dinilai setelah combat dicoba.

## Hadiah dan perkembangan antar-run

Selective rewards memberi nilai pada apa yang dilepas ketika pemain memilih sesuatu. **Contoh ilustratif:** pemain mungkin mempertimbangkan senjata yang mengisi peran baru, modifikasi yang memperkuat kombinasi saat ini, atau pemulihan sebelum rute berisiko. Ketiganya menggambarkan beda manfaat dan biaya peluang. Kategori, distribusi, jumlah opsi, dan aturan melewati hadiah tetap TBC.

Antar-run, pengetahuan pemain dapat membuka pendekatan baru dan unlock konten dapat memperluas pilihan. Fondasinya menghindari keunggulan statistik permanen yang mendorong grinding. [Echo System](echo-system.md) menambahkan Influence sementara dari karakter lain, Remnants yang dapat ditemukan lintas run, dan Discovery persisten. Semua karakter harus dapat menyelesaikan run tanpa Echo. Syarat pembukaan konten, dukungan pemulihan, dan detail resource masih terbuka.

## Harga yang berbeda untuk setiap karakter

**Arah desain.** Tiap karakter mendapat trade-off yang berkaitan dengan hasratnya. Gagasan **Proposed** dalam profil menggali disiplin dan keunggulan [Raden](../02-characters/raden-mandala.md#gameplay), ilmu terlarang [Indrayani](../02-characters/indrayani.md#gameplay), mastery dan corruption [Rastra](../02-characters/rastra-sewakotma.md#gameplay), serta survival dan oportunisme [Pandung](../02-characters/pandung-cora.md#gameplay). The Mark memungkinkan serangan spiritual dan regenerasi dalam canon Rastra dengan konsekuensi corruption; penerjemahan regenerasi dan konsekuensinya ke mekanik combat belum disetujui. Passive dan resource per karakter masih terbuka, dan tidak ada meter corruption universal yang diwajibkan.

## Replay, ketidakpastian, dan durasi

Setiap run merupakan kemungkinan perjalanan independen. Kekalahan mengakhiri upaya itu dan replay tidak memerlukan cerita kebangkitan atau time loop. Echo tidak mengubah independensi cerita maupun menetapkan time loop. Aturan retensi Echo, snapshot run dan konsumsi tercatat di [Echo System](echo-system.md); detail pemulihan dan retreat masih TBC.

Randomness terutama memberi variasi pada rute, encounter, hadiah, dan build yang terbentuk. Pemain perlu bisa memahami apa yang membuat suatu tindakan berhasil atau gagal. **Proposed untuk pembahasan combat:** damage dan ketersediaan aksi deterministik secara default, disertai enemy intent yang diberi petunjuk. Variasi damage, tampilan intent, dan seed belum ditetapkan.

Target **40–60 menit untuk run sukses lengkap** memberi ruang bagi perubahan build dan pendekatan dari konflik regional ke konflik personal. Durasi itu juga memperbesar biaya kekalahan di akhir dan risiko repetisi jika encounter terlalu serupa. Save/resume harus mempertahankan snapshot Echo dan tidak mengulang konsumsi atau reward; satu active run per profil menjadi fondasi Echo. Detail penyimpanan, pemulihan dan pacing masih terbuka.

## Combat Foundation — Round 1

**Approved parsial · Keputusan pemilik, 29 November 2026.** Empat pilihan berikut telah dipilih secara eksplisit; Combat System & Arsenal Building secara keseluruhan masih dalam pembahasan. Lima pilihan yang belum dijawab tetap TBC.

| ID | Arah disetujui | Batas keputusan |
|---|---|---|
| COMBAT-A2 (opsi A) | Player–Enemy Phase | Pemain menyelesaikan fase tindakannya sebelum fase musuh. Urutan tindakan antar musuh, timing efek, fase pembuka dan pengecualian reaction/interrupt belum ditetapkan. |
| COMBAT-A3 (opsi B) | Active Weapon Actions | Hanya aksi dari senjata aktif yang dapat digunakan sebagai aksi senjata; akses aksi senjata lain memerlukan swap. Aksi umum dan ability karakter, waktu, biaya serta batas swap tetap TBC. |
| COMBAT-A6 (opsi F) | Hybrid Defense | Beberapa metode pertahanan dapat berdampingan sesuai karakter dan senjata, dengan pertahanan dasar yang tersedia. Aturan Block, Guard, Parry/Counter, Evasion, Disruption, resource dan distribusi metode belum disetujui. |
| COMBAT-A9 (opsi E) | Single/multiple enemies | Dukung encounter satu atau beberapa musuh, targeting individual, AoE, dan kemungkinan interaksi posisi terbatas bila diperlukan. Tidak menetapkan grid, formasi, jumlah maksimum musuh atau rumus target. |

| ID | Pertanyaan TBC |
|---|---|
| COMBAT-A1 | Action economy: single action, AP, slot, stamina atau hybrid; jumlah, biaya, regenerasi dan carryover belum ditetapkan. |
| COMBAT-A4 | Weapon swap: kapan dapat dilakukan, biaya, batas, cooldown, efek kontekstual dan apakah boleh di tengah fase. |
| COMBAT-A5 | Penggunaan aksi berulang: batas per fase, cooldown, biaya atau syarat aksi; aturan reusable G05 tidak berarti semua aksi dapat diulang tanpa batas. |
| COMBAT-A7 | Enemy intent: informasi tindakan, nilai, pengecualian, discovery dan visibilitas. |
| COMBAT-A8 | Combat randomness: damage, accuracy, crit, evasion dan status. G11 tetap berlaku; deterministik secara default masih usulan, bukan keputusan baru. |

Keempat keputusan kompatibel: struktur fase menyediakan ruang untuk memilih aksi senjata aktif dan pertahanan terhadap satu atau beberapa ancaman. Namun, action economy memengaruhi trade-off swap, pengulangan aksi dan pertahanan; enemy intent memengaruhi keterbacaan pertahanan, sedangkan randomness menentukan reliabilitas rencana. Ini adalah implikasi desain, bukan aturan tambahan yang disetujui.

**Urutan pembahasan yang diusulkan:** action economy terlebih dahulu, kemudian weapon swap, action repetition, enemy intent dan combat randomness. Evaluasi integrasi pertahanan, targeting dan pacing setelahnya. Tidak ada angka AP, damage, jumlah aksi, ability, senjata spesifik, UI atau aturan balancing dari sandbox yang disetujui. Prototipe combat-first satu karakter (G12) tetap berlaku; implementasi belum diotorisasi.

## Prototipe combat-first

Perkiraan lama 20–35 menit, termasuk contoh sekitar 30 menit, telah digantikan G04.

Prototipe pertama direncanakan untuk satu karakter. Pertanyaan validasinya adalah apakah aksi senjata memiliki kegunaan yang berbeda, apakah swap menghasilkan pilihan bermakna, apakah lawan yang berbeda menuntut respons berbeda, dan apakah pemain punya alasan mencoba strategi lain pada run berikutnya. Karakter, senjata, musuh, jumlah konten, dan spesifikasi prototipe masih [TBC](../handbook/open-decisions.md#5-gameplay).

---

[Sebelumnya · Game Identity](game-identity.md) · [Indeks Volume III](README.md) · [Berikutnya · Echo System](echo-system.md)
