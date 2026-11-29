# Membangun PDF Nusantara Dungeon

Edisi pembaca terbit di [exports/Nusantara_Dungeon_Official_Compendium.pdf](../../exports/Nusantara_Dungeon_Official_Compendium.pdf). Gunakan pembaca PDF yang mendukung tautan internal dan panel bookmark untuk menelusuri enam volume serta bagian opsional *Beyond the Veil*.

## Penyiapan Windows

Gunakan Python 3.10 atau lebih baru dan Pango 64-bit. Jika Pango belum tersedia, ikuti bagian Windows pada [panduan instalasi WeasyPrint](https://doc.courtbouillon.org/weasyprint/stable/first_steps.html#windows). Dengan MSYS2, jalankan ini sekali di shell **MSYS2 UCRT64**.

```sh
pacman -S mingw-w64-ucrt-x86_64-pango
```

Dari PowerShell di root repositori, buat lingkungan Python dan pasang dependensi. Sesuaikan lokasi DLL jika MSYS2 dipasang di lokasi lain.

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r tools/compendium/requirements.txt
$env:WEASYPRINT_DLL_DIRECTORIES = 'C:\msys64\ucrt64\bin'
.\.venv\Scripts\python.exe -m weasyprint --info
```

Build edisi ini diverifikasi langsung di Windows x64 dengan Python 3.11.0, WeasyPrint 68.0, dan Pango 1.56.4 dari paket Windows resmi WeasyPrint. Fontconfig pada lingkungan uji diarahkan ke folder font Windows. Jalur instalasi MSYS2 di atas mengikuti panduan resmi. Di Linux atau macOS dengan Pango dan Fontconfig yang sudah tersedia, pasang berkas dependensi yang sama dalam virtual environment dan jalankan dengan Python dari lingkungan tersebut.

Templat mengutamakan Noto Serif dan Noto Sans bila terpasang. Hasil uji menggunakan Georgia dan Arial lokal, dengan Times New Roman sebagai fallback glif. PDF menyematkan subset karakter yang dipakai. Repositori tidak mendistribusikan berkas font, dan konfigurasi font lain dapat mengubah pagination.

## Rebuild

Aktifkan virtual environment yang sudah disiapkan, atau gunakan executable Python-nya secara langsung seperti contoh di atas. Dari root repositori, jalankan perintah ini.

```powershell
python tools/compendium/build.py
```

Build berikutnya berjalan offline. Renderer hanya dapat membuka aset lokal yang telah dipilih oleh pipeline. Gunakan `--output "D:\lokasi\Compendium.pdf"` untuk salinan tinjauan. Jika pembaca PDF sedang mengunci edisi lama ketika build menggantinya, tutup tab tersebut dan ulangi perintah. Berkas lama dipertahankan bila penulisan gagal.

## Memperbarui edisi

1. Perbarui materi pada bab dokumentasi yang memilikinya. `publication.json` memilih bagian pembaca yang diterbitkan utuh. Daftarkan sumber, pilih heading, dan beri bab `id` yang unik dan stabil. Pisahkan bagian administratif dan teknis di sumber, dan letakkan pengungkapan spoiler dalam `bonus` atau `inlineSpoiler` untuk profil dengan Narrative terpadu. `inlineSpoiler` menerbitkan prosa lengkap dari heading dalam details GitHub ke halaman PDF terpisah, dengan tautan buka/lewati menuju Gameplay; jangan menggandakan pengungkapan yang sama dalam `bonus`. Riwayat, motif, dan konflik tetap berada di bab pembaca. Pengecualian blok pada manifest saat ini hanya mencegah pengulangan ornamen dan gambar sumber.
2. Keenam bagian Public Narrative V3 memakai jalur yang dilindungi. Perubahan prosa memerlukan persetujuan eksplisit. Setelah perubahan yang disetujui, sinkronkan salinan profil dengan perintah di bawah. Sumber Markdown V3 tetap menjadi tempat penyuntingan. Raden, Indrayani, dan Rastra telah disetujui; status narasi lain tidak berubah. Verifikasi HTML membandingkan semua blok yang dirender dengan bagian sumber lengkap, termasuk urutan, kutipan, motto, dan penekanan.
3. Rebuild dan tinjau PDF. Periksa nomor daftar isi terhadap halaman sebenarnya, navigasi dua arah profil dan papan konsep, tautan lewati spoiler, perubahan pagination, serta keterbacaan teks dan gambar. Papan konsep tetap memakai PNG asli. `print.css` dan `template.html` mengatur tata letak buku.

```powershell
python tools/compendium/build.py --check-mirrors
python tools/compendium/build.py --sync-mirrors
```

Pemeriksaan hanya membaca. Sinkronisasi memperbarui isi dua daerah `GENERATED V3` pada tiap profil, termasuk identitas dan cerita beserta motto. Kedua mode salinan dapat dijalankan tanpa Pango. Build biasa memeriksa salinan dan menolak drift sebelum merender PDF.
