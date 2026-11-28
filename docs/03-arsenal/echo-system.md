[Compendium](../README.md) · [Volume III](README.md)

*Volume III · The Arsenal · Chapter III*

# Echo System

*Every journey leaves an echo.*

**Approved Game Design · 28 November 2026.** Fondasi Round 1–3 dan aturan tambahan ECHO-G01–ECHO-G10 disetujui pemilik. Desain ini belum diimplementasikan atau diuji. Nilai balancing, konten spesifik dan detail integrasi combat masih TBC.

Setiap perjalanan dapat meninggalkan dampak bagi perjalanan berikutnya. Pemain mengenal seorang karakter bukan hanya melalui perjalanannya sendiri, tetapi juga melalui cara karakter lain menanggapi konsekuensi yang ditinggalkannya. Antitesis menjadi dasar variasi strategi, bukan sekadar keterangan lore.

## Identitas dan batas naratif

Tujuan sistem: menerjemahkan lore ke gameplay, memperkenalkan karakter melalui pengalaman bermain, membangun identitas khas game, meningkatkan replayability dan mendorong eksplorasi keempat karakter tanpa mewajibkannya. Echo merupakan gabungan challenge modifier, environmental storytelling, dan pengaruh filosofis; bukan relationship meter atau sumber grinding statistik permanen.

- Setiap run merupakan kemungkinan perjalanan independen. Keempat protagonis tidak berpapasan secara fisik di dungeon, tidak saling direkrut, dilawan, atau dibunuh dalam run. Jejak, catatan, kesempatan dan konsekuensi menggantikan interaksi langsung.
- Remnants memiliki representasi naratif dalam run tempat ditemukan. Keterhubungan state antar-run adalah abstraksi gameplay, bukan time loop, multiverse, kronologi bersama, atau hukum supernatural baru. Hasil alternatif tidak menetapkan ending universal maupun canon baru.
- Setiap karakter harus dapat menyelesaikan game tanpa Echo. Jumlah Echo bukan ukuran kekuatan. Antitesis tidak berarti permusuhan; hasil yang sama bisa memunculkan respons yang berlainan.
- Sistem merupakan bagian gameplay standar. Efek tertentu wajib diterima bila aktif, sementara kesempatan bersifat pilihan dan pengaruh negatif dapat ditangani dalam dungeon.
- Tiga komponen berbeda: **Influence** (konsekuensi run), **Remnants** (peninggalan tindakan), **Discovery** (pengetahuan dan akses konten yang bertahan). Keduanya yang pertama dapat bersumber dari tindakan sama tanpa menduplikasi fungsi atau reward.

Desain mengikuti struktur run independen ala Slay the Spire dan inspirasi konsekuensi karakter Fear & Hunger, bukan simulasi NPC atau pewarisan skill tree secara otomatis. Empat pilar Game Identity tetap berlaku.

## Character Influence Matrix

Bobot primer dan sekunder adalah klasifikasi gameplay terarah, bukan perubahan hierarki antitesis naratif. Keenam antitesis canon tetap mengikuti Narrative Bible. Panah menunjuk dari pemberi ke penerima.

**Siklus primer:** Raden → Pandung → Indrayani → Rastra → Raden.

| Sumber | Raden | Indrayani | Rastra | Pandung |
|---|---|---|---|---|
| Raden | — | Sekunder | Sekunder | Primer |
| Indrayani | Sekunder | — | Primer | Sekunder |
| Rastra | Primer | Sekunder | — | Sekunder |
| Pandung | Sekunder | Primer | Sekunder | — |

| Arah primer | Antitesis canon | Ruang eksplorasi mekanik (bukan efek final) |
|---|---|---|
| Raden → Pandung | Privilege and Poverty | Kelangkaan, kesempatan, kebebasan, nilai resource. |
| Pandung → Indrayani | Greed and Necessity | Kebutuhan, ambisi, efisiensi, batas keserakahan. |
| Indrayani → Rastra | Obsession and Sacrifice | Kekuatan yang dicari dibandingkan beban yang ditanggung; risiko, pengorbanan, pembatasan. |
| Rastra → Raden | Recognition and Disgrace | Pengakuan, kegagalan, tanggung jawab, ketekunan. |

| Arah sekunder | Antitesis canon | Ruang eksplorasi mekanik |
|---|---|---|
| Raden → Indrayani | Authority and Power | Batas atau kebebasan pemanfaatan kekuatan. |
| Indrayani → Raden | Authority and Power | Manfaat kekuatan dibandingkan biaya. |
| Raden → Rastra | Recognition and Disgrace | Disiplin dan pencapaian objektif. |
| Rastra → Indrayani | Obsession and Sacrifice | Pengendalian kekuatan dan pengorbanan. |
| Indrayani → Pandung | Greed and Necessity | Keuntungan langka dengan risiko. |
| Pandung → Raden | Privilege and Poverty | Keterbatasan resource dan kesempatan. |
| Rastra → Pandung | Responsibility and Survival | Keuntungan yang menuntut komitmen. |
| Pandung → Rastra | Responsibility and Survival | Efisiensi survival dibandingkan reward lain. |

Setiap Influence harus memiliki alasan mengapa sumber menghasilkannya, mengapa penerima menanggapinya secara berbeda, dan keputusan gameplay apa yang ditimbulkan. Tema di atas bukan ability, angka, event atau fakta canon baru. Asal The Mark dan hukum spiritual tidak berubah.

## Influence

Influence adalah modifier atau kesempatan kontekstual yang dihasilkan dari hasil run karakter lain. Tidak ada self-Influence.

### Pembentukan dan kategori

| Kategori | Pemicu |
|---|---|
| Triumph | Kemenangan atau ending yang memenuhi kondisi. |
| Adversity | Kekalahan setelah pencapaian bermakna. |
| Conviction | Keputusan, prinsip atau objektif personal yang bermakna, terlepas dari menang atau kalah. |

Hasil akhir, pencapaian personal dan keputusan penting menentukan efek. Kategori tidak menentukan polaritas: buff, debuff, efek bermata dua dan kesempatan dapat muncul sesuai konteks. Kelayakan berdasarkan milestone gameplay (progres, encounter atau objektif bermakna), bukan durasi. Kekalahan dini dan abandon tidak menghasilkan Influence atau menghapus pengaruh lama.

Run yang memenuhi syarat dapat menghasilkan nol sampai tiga Influence, paling banyak satu untuk setiap penerima. Jika beberapa kategori cocok untuk satu penerima, aturan prioritas eksplisit berdasarkan relevansi memilih satu efek; Conviction tidak selalu menang. Primer lebih konsisten saat syarat terpenuhi, sekunder lebih kontekstual. Ambang, kondisi dan prioritas spesifik masih TBC.

### Penyimpanan dan bobot

Setiap penerima memiliki satu slot per sumber lain: satu primer, dua sekunder, total tiga per karakter dan dua belas slot terarah di seluruh roster. Hasil sumber terbaru yang menghasilkan Influence sah untuk penerima tersebut menggantikan pengaruh lama dari sumber yang sama; hasil tanpa Influence tidak menghapusnya. Run karakter lain tidak mengonsumsi slot milik penerima.

Primer dapat bersifat Minor hingga Major, sekunder Minor hingga Moderate. Kekuatan mengacu pada perubahan strategi, bukan persentase statistik. Efek yang kompatibel dapat digabung dalam batas balancing; apabila aturan yang tidak kompatibel bertentangan, primer mendapat prioritas, tanpa otomatis membatalkan seluruh efek sekunder. Komposisi numerik, cap, serta aturan konflik sesama sekunder masih TBC.

Bentuk inti: stat modifier, conditional modifier, resource modifier, encounter modifier dan narrative modifier. Unique ability sementara dan world modifier merupakan ruang lanjutan. Soul Inheritance, starting equipment modifier dan psychological trait sebagai subsistem independen tidak termasuk cakupan yang disetujui.

### Aktivasi dan konsumsi

Pada awal run, Influence yang dibawa penerima ditetapkan sebagai snapshot. Efek dapat aktif sejak awal, pada stage tertentu atau ketika event/kondisi relevan terpenuhi. Save/resume mempertahankan snapshot; fondasi awal mendukung satu active run per save profile.

| Jenis | Syarat konsumsi |
|---|---|
| Run-wide modifier | Run penerima selesai dan memenuhi syarat konsumsi. |
| Stage-specific | Stage atau efek terkait diselesaikan. |
| Event-based | Event diselesaikan dan pilihan eksplisit dikonfirmasi, termasuk penolakan. |
| Single-use | Kemampuan benar-benar digunakan. |
| Purifiable | Kondisi penetralan dipenuhi. |

Influence bergerak dari generated, pending, assigned, activated, lalu consumed atau retained. Aktivasi tidak selalu sama dengan konsumsi. Bila syarat konsumsi belum terpenuhi, efek tetap pending pada run penerima mendatang; yang sudah dikonsumsi tidak dipulihkan akibat gagal atau menutup game. Hasil sumber baru yang sah dapat mengganti pengaruh pending. Tidak ada stacking berulang dari sumber sama.

Passive Influence diterapkan otomatis; Opportunity Influence dapat diterima atau ditolak saat ditemukan; Adverse Influence diterapkan otomatis namun dapat diatasi. Penolakan eksplisit mengonsumsi kesempatan, tetapi kegagalan menemukan event tidak. Debuff wajib yang signifikan harus punya solusi yang realistis dan tidak bergantung sepenuhnya pada RNG, serta fallback setelah kegagalan berulang. Fallback menghentikan kerugian tanpa memberi hadiah kegagalan; pemain tidak wajib memainkan sumber untuk menghapus debuff. Detail biaya, ambang fallback dan penanganan efek ganda masih TBC.

## Remnants

Remnants merupakan jejak fisik atau situasional yang dapat ditemukan dalam perjalanan lain, termasuk oleh sumbernya sendiri. Tidak harus terbentuk akibat kemenangan atau kekalahan.

| Kategori | Cara terbentuk | Contoh konseptual |
|---|---|---|
| Deliberate | Keputusan pemain yang disengaja dan berbiaya | Barang, persediaan, pesan atau catatan tersembunyi. |
| Residual | Otomatis dari tindakan yang memenuhi kondisi | Jejak pertarungan, sisa ritual, kondisi lokasi. |

Terdapat dua slot global bersama, satu Deliberate dan satu Residual. Deliberate yang baru hanya mengganti isi lama dengan konfirmasi pemain. Residual mengganti isi slotnya berdasarkan validitas dan prioritas otomatis yang ditetapkan; tidak boleh menimpa Deliberate. Tidak ada akumulasi tanpa batas.

Kemunculan kontekstual mengikuti stage, jenis event, keadaan karakter dan rute; tidak selalu dijamin. Jalur yang dapat dicari pemain untuk menemukan Remnant menjadi arah pengembangan, bukan jaminan memperoleh barang tertentu. Event dirancang eksplisit, tidak memerlukan simulasi dunia real-time.

Konsumsi mengikuti jenis. Contoh konseptual: persediaan habis ketika diambil; barang dapat diambil atau ditukar; catatan dapat dibaca kembali tanpa reward mekanik tak terbatas; jejak atau sisa ritual dapat dikonsumsi, diubah atau dinetralkan ketika event diselesaikan. Pemain boleh tidak berinteraksi.

Remnant sah yang tindakannya telah selesai dapat bertahan setelah kekalahan. Deliberate membutuhkan pengorbanan bermakna; Remnant bernilai tinggi memerlukan progres memadai. Abandon tidak boleh menduplikasi barang, membatalkan biaya yang telah dibayar, atau menjadi jalur farming. Kebijakan detail commit pada abandon masih perlu spesifikasi, tanpa menghilangkan integritas tindakan yang telah sah.

Respons dapat berbeda sesuai karakter: level 1 variasi narasi; level 2 variasi reward, biaya atau pilihan; level 3 interaksi eksklusif jika benar-benar relevan. Utamakan reuse premis, lokasi dan aset daripada membuat empat event lengkap untuk setiap peninggalan.

## Discovery

Discovery menyimpan pengetahuan dan akses konten secara persisten, bukan peningkatan statistik permanen. Character Discovery mencatat pemahaman identitas dan antitesis; Influence Discovery mencatat sumber, nama, efek dan kondisi yang telah ditemukan; World Discovery membuka informasi dan variasi event atau interaksi. Compendium dalam game menjadi rujukan yang berkembang melalui pengalaman.

Character selection menampilkan sumber, bobot, efek aktif/siap dibawa, dan kondisi penting agar pemain dapat membuat keputusan dengan informasi cukup. Kemungkinan Influence, resep dan event yang belum ditemukan tetap tersembunyi. Informasi yang sudah ditemukan dapat ditinjau kembali. Tidak ada kewajiban menyelesaikan compendium untuk memenangkan game; unlock memperluas pilihan, bukan menjadikan build tanpa Echo tidak layak.

Catatan Discovery adalah pengalaman atau kemungkinan yang ditemukan pemain, bukan deklarasi bahwa semuanya terjadi dalam sejarah canon.

## Integrasi run dan fairness

Alur: pilih karakter dan lihat Influence → tetapkan snapshot → jalani combat, rute dan event → selesaikan tindakan Remnant/Discovery dan konsumsi sesuai kondisi → evaluasi hasil run → perbarui Influence sah bagi penerima lain → kembali ke character selection.

Satu tindakan dapat menghasilkan Influence dan Remnant, tetapi keduanya harus memiliki fungsi berbeda dan tidak menggandakan reward secara tidak proporsional. Mutasi persistent state harus terjadi tepat sekali untuk tindakan sah; save/resume tidak boleh mengulang konsumsi, penulisan, reward atau biaya. Tidak diperlukan anti-cheat berlebihan untuk single-player. Detail penyimpanan, transaksi, pemulihan dan edge case akan dirancang sebelum implementasi.

Setiap pengaruh harus diuji terhadap kemampuan bermain tanpa Echo, kombinasi modifier, kelayakan solusi debuff, farming kekalahan/retreat, serta kejelasan informasi. Hindari peningkatan daya permanen, loop hukuman yang tak dapat diputus dan strategi yang mewajibkan pergantian karakter.

## Dependensi dan scope

**Fondasi disetujui, implementasi belum diotorisasi.** Combat-first satu karakter (G12) tetap menjadi prototipe pertama. Echo baru diprototipe setelah core combat, resource, progression dungeon, event dan run lifecycle dapat dimainkan.

Rencana produksi yang diusulkan (bukan kuota konten final):

| Tahap | Scope dan kriteria |
|---|---|
| Foundation | Satu run dasar tanpa Echo, combat dan event dapat diuji. |
| Echo Prototype | Empat arah primer dengan contoh Triumph/Adversity, satu event per kategori Remnant, Discovery sederhana; uji variasi dan keamanan state. |
| Core Expansion | Tambahkan arah sekunder, event serta penanganan negatif; semua karakter tetap viable tanpa Echo. |
| Narrative Integration | Conviction, objektif personal, respons event dan compendium lebih lengkap. |
| Advanced Echo | Unique ability dan world modifier hanya bila sistem dasar terbukti menarik. |

Delapan efek prototype dan kemungkinan 36 kombinasi (12 arah × 3 kategori) adalah ilustrasi scope, bukan jumlah final. Angka balancing, ability, event, milestone, fallback, distribusi, aturan konflik rinci dan schema penyimpanan tetap TBC. Contoh nama atau efek dari brainstorming tidak ditetapkan sebagai konten resmi. Tidak ada perubahan kode Godot, canon atau desain visual dalam persetujuan ini.

---

[Sebelumnya · Core Gameplay](core-gameplay.md) · [Indeks Volume III](README.md) · [Decision Register](../handbook/decision-register.md#echo-system) · [Lanjut ke Fogbound Paths](../05-dungeon/fogbound-paths.md)
