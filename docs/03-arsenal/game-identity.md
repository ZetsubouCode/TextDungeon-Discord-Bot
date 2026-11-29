[Compendium](../README.md) · [Volume III](README.md)

*Volume III · The Arsenal · Chapter I*

# Game Identity

Di balik kabut, memahami senjata sama pentingnya dengan menemukan senjata baru. Pemain membawa satu dari empat karakter, membaca jalan yang mulai tersingkap, dan menyusun arsenal untuk menghadapi ancaman yang semakin pribadi. Setiap pilihan membawa harga yang berbeda bagi karakter yang menjalaninya.

Nusantara Dungeon adalah **single-player, supernatural, turn-based arsenal-building roguelite** berlatar alternate-history Nusantara. *The Price of Desire* menyatukan empat kemungkinan perjalanan independen dalam malapetaka yang sama. Target satu run sukses lengkap adalah **40–60 menit**, dengan rute Fogbound Paths dan meta progression melalui pengetahuan dan akses konten. [Echo System](echo-system.md) merupakan desain gameplay yang disetujui untuk variasi antar-run melalui antitesis, tanpa mengganti empat pilar atau mewajibkan peningkatan statistik permanen.

<p align="center"><img src="../../assets/branding/the-price-of-desire.svg" width="400" alt="Ornamen garis emas dengan wajik di tengah"></p>

## Empat pilar

### Master Your Arsenal

Susun koleksi senjata dengan peran yang saling melengkapi. Setiap senjata aktif menyediakan beberapa aksi berulang. Menguasai arsenal berarti memahami kegunaan aksi dan kapan beralih senjata. Bila sistem hanya meminta pemain menarik dan membuang aksi sekali pakai, koleksi senjatanya belum memenuhi tujuan pilar ini.

### Every Power Has a Price

Pertimbangkan manfaat, risiko, biaya peluang, dan konsekuensi yang ikut terbawa ke keputusan berikutnya. Harga harus dapat memengaruhi pilihan pemain, mulai dari apa yang layak diambil sekarang hingga apa yang rela dikorbankan demi tujuan karakter.

### The Dungeon Knows You

Manifestasi kolektif makin bergeser ke konflik karakter yang dipilih saat perjalanan mendekati sumber. Misteri muncul dari apa yang belum terlihat, sementara petunjuk yang tersedia memberi dasar bagi pemain untuk menilai risiko.

### Decisions Over Repetition

Hadiah dan encounter seharusnya memberi alasan untuk membaca situasi, mengubah rencana, dan mencoba pendekatan lain. Tantangan bersandar pada pemahaman dan adaptasi, sehingga pilihan rute dan build tetap berarti tanpa kewajiban grinding.

## G01–G12

**Approved · Keputusan pemilik proyek, 28 November 2026.** Tabel ini menetapkan arah desain. Kolom batas menjelaskan apa yang masih terbuka.

| ID | Arah yang disetujui | Batas desain |
|---|---|---|
| G01 | **Turn-based Arsenal Roguelite** | Single-player supernatural dungeon crawler dengan strategi berbasis senjata. Player–Enemy Phase disetujui (COMBAT-A2); detail algoritme giliran masih TBC. |
| G02 | **Empat pilar gameplay** | Master Your Arsenal, Every Power Has a Price, The Dungeon Knows You, dan Decisions Over Repetition menjadi dasar evaluasi desain. |
| G03 | **Fogbound Paths (hybrid)** | Peta node bercabang berpadu dengan pilihan encounter berurutan dan informasi yang terungkap bertahap. Graf, jarak pandang, dan backtracking masih TBC. |
| G04 | **Target run 40–60 menit** | Target untuk satu run sukses lengkap. Durasi aktual perlu diuji. Rekomendasi compact run 20–35 menit berstatus Deprecated. |
| G05 | **Senjata aktif dengan beberapa aksi** | Senjata memberi aksi yang dapat digunakan kembali. Hanya aksi senjata aktif disetujui (COMBAT-A3); jumlah aksi, biaya swap, batas, dan detail ketersediaannya masih TBC. |
| G06 | **Progresi hybrid dengan penekanan horizontal** | Perluas opsi dan sinergi dengan pertumbuhan daya yang terukur. Hindari penggantian linear wajib dan inflasi statistik. |
| G07 | **Selective rewards** | Hadiah melibatkan pilihan dan biaya peluang. Jumlah opsi, pool, kemungkinan melewati hadiah, pemulihan, dan distribusi masih TBC. |
| G08 | **Harga khusus per karakter** | Trade-off mencerminkan hasrat tiap karakter. Passive dan resource final masih TBC. Meter corruption bersama tidak diwajibkan. |
| G09 | **Content & knowledge unlock** | Meta progression memperluas opsi dan pemahaman pemain, tanpa grinding statistik permanen. Fondasi Echo telah disetujui; syarat dan cakupan unlock spesifik masih TBC. |
| G10 | **Perjalanan independen tanpa time loop** | Gagal dan bermain ulang tidak memerlukan kebangkitan atau perjalanan waktu. Tidak ada satu rute menang universal. Echo mempertahankan independensi cerita; aturan retensi Echo disetujui, detail penyimpanan dan retreat masih TBC. |
| G11 | **Randomness terutama di encounter, hadiah, dan build** | Ketidakpastian terukur dan aturan combat terbaca. Variasi damage, visibilitas intent, seed, dan implementasi RNG masih TBC. |
| G12 | **Prototipe satu karakter, combat-first** | Validasi inti combat mendahului produksi empat karakter lengkap. Pilihan karakter, jumlah konten, waktu, dan spesifikasi prototipe masih TBC. |

## Mengapa format ini

Dungeon RPG persisten memberi ruang lebih besar untuk perjalanan dan pertumbuhan jangka panjang. Grid tactics memberi bobot pada posisi dan membutuhkan ruang tempur yang dirancang untuk itu. Action roguelite menitikberatkan eksekusi real-time. Format turn-based berbasis senjata memberi ruang untuk membaca situasi dan menguji strategi dalam beberapa run.

## Batas prototipe dan rujukan

Lingkup combat yang terbatas juga memungkinkan produksi solo dimulai dari satu karakter.

Godot 4.x dengan GDScript adalah arah teknis yang direncanakan. Desktop menjadi preferensi awal dengan pertimbangan kompatibilitas Android. Dukungan platform final masih TBC.

Lanjutkan ke [Core Gameplay](core-gameplay.md), [Fogbound Paths](../05-dungeon/fogbound-paths.md), atau [Decision Register](../handbook/decision-register.md#g01g12).

---

[Indeks Volume III](README.md) · [Berikutnya · Core Gameplay](core-gameplay.md)
