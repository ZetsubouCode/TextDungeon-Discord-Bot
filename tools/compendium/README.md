# Membangun PDF Nusantara Dungeon

Edisi pembaca terbit di [exports/Nusantara_Dungeon_Official_Compendium.pdf](../../exports/Nusantara_Dungeon_Official_Compendium.pdf). Gunakan pembaca PDF yang mendukung tautan internal dan panel bookmark untuk menelusuri enam volume serta bagian opsional *Beyond the Veil*.

## Penyiapan Windows

Jika `.venv` sudah disiapkan, langsung ikuti langkah rebuild. Untuk checkout baru, gunakan Python x64 3.10 atau lebih baru dan Pango 64-bit. Ikuti bagian Windows pada [panduan instalasi WeasyPrint 68.0](https://doc.courtbouillon.org/weasyprint/v68.0/first_steps.html#windows). Jika menggunakan MSYS2, jalankan ini sekali di shell **MSYS2 UCRT64**.

```sh
pacman -S mingw-w64-ucrt-x86_64-pango
```

Dari PowerShell di root repositori, buat lingkungan Python dan pasang dependensi.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r tools/compendium/requirements.txt
```

`rebuild.ps1` menguji apakah WeasyPrint bisa memuat DLL sebelum merender PDF. Skrip mencoba `.venv/weasy-native` dan konfigurasi font di folder itu terlebih dahulu, lalu `WEASYPRINT_DLL_DIRECTORIES`, instalasi MSYS2 UCRT64 di drive Windows, dan lokasi bawaan WeasyPrint. Jika memakai MSYS2 di lokasi khusus dan belum punya DLL lokal proyek, atur `$env:WEASYPRINT_DLL_DIRECTORIES` ke folder `ucrt64\bin` sebelum rebuild.

Jika semua lokasi gagal, pesan error menampilkan lokasi yang sudah diuji. Pastikan dependensi Python sudah terpasang dan folder Pango berasal dari instalasi x64 yang lengkap. Jika `.venv` dibuat ulang, siapkan kembali Pango melalui MSYS2 atau runtime lokal.

Build edisi ini diverifikasi di Windows x64 dengan Python 3.11.0, WeasyPrint 68.0, dan Pango 1.56.4 dari [paket Windows WeasyPrint](https://github.com/Kozea/WeasyPrint/releases/tag/v68.0). Fontconfig pada lingkungan uji diarahkan ke folder font Windows. Di Linux atau macOS dengan Pango dan Fontconfig yang sudah tersedia, pasang dependensi yang sama dalam virtual environment dan jalankan `python tools/compendium/build.py` dengan Python dari lingkungan tersebut.

Templat mengutamakan Noto Serif dan Noto Sans bila terpasang. Hasil uji menggunakan Georgia dan Arial lokal, dengan Times New Roman sebagai fallback glif. PDF menyematkan subset karakter yang dipakai. Repositori tidak mendistribusikan berkas font, dan konfigurasi font lain dapat mengubah pagination.

## Rebuild

Dari PowerShell di root repositori, jalankan perintah ini untuk memperbarui PDF di `exports/`. Skrip memakai Python dari `.venv` secara langsung.

```powershell
.\tools\compendium\rebuild.ps1
```

Untuk membuat salinan tinjauan dengan nama berbeda, jalankan perintah berikut.

```powershell
.\tools\compendium\rebuild.ps1 --output ".\exports\Compendium Preview.pdf"
```

Setelah penyiapan, rebuild berjalan offline. Renderer hanya dapat membuka aset lokal yang telah dipilih oleh pipeline. Jika pembaca PDF sedang mengunci edisi lama ketika build menggantinya, tutup tab tersebut dan ulangi perintah. Berkas lama dipertahankan bila penulisan gagal.

## Memperbarui edisi

1. Perbarui materi pada bab dokumentasi yang memilikinya. `publication.json` memilih bagian pembaca yang diterbitkan utuh. Daftarkan sumber, pilih heading, dan beri bab `id` yang unik dan stabil. Pisahkan bagian administratif dan teknis di sumber, dan letakkan pengungkapan spoiler dalam `bonus` atau `inlineSpoiler` untuk profil dengan Narrative terpadu. `inlineSpoiler` menerbitkan prosa lengkap dari heading dalam details GitHub ke halaman PDF terpisah, dengan tautan buka/lewati menuju Gameplay; jangan menggandakan pengungkapan yang sama dalam `bonus`. Riwayat, motif, dan konflik tetap berada di bab pembaca. Pengecualian blok pada manifest saat ini hanya mencegah pengulangan ornamen dan gambar sumber.
2. Keenam bagian Public Narrative V3 memakai jalur yang dilindungi. Perubahan prosa memerlukan persetujuan eksplisit. Setelah perubahan yang disetujui, sinkronkan salinan profil dengan perintah di bawah. Sumber Markdown V3 tetap menjadi tempat penyuntingan. Narasi keempat protagonis telah disetujui; bagian dunia yang belum difinalisasi tetap kandidat. Verifikasi HTML membandingkan semua blok yang dirender dengan bagian sumber lengkap, termasuk urutan, kutipan, motto, dan penekanan.
3. Rebuild dan tinjau PDF. Periksa nomor daftar isi terhadap halaman sebenarnya, navigasi dua arah profil dan papan konsep, tautan lewati spoiler, perubahan pagination, serta keterbacaan teks dan gambar. Papan konsep tetap memakai PNG asli. `print.css` dan `template.html` mengatur tata letak buku.

```powershell
.\tools\compendium\rebuild.ps1 --check-mirrors
.\tools\compendium\rebuild.ps1 --sync-mirrors
```

Pemeriksaan hanya membaca. Sinkronisasi memperbarui isi dua daerah `GENERATED V3` pada tiap profil, termasuk identitas dan cerita beserta motto. Kedua mode salinan dapat dijalankan tanpa Pango. Build biasa memeriksa salinan dan menolak drift sebelum merender PDF.
