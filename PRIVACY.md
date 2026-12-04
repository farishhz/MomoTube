# Privasi & Penyimpanan Data — MomoTube

MomoTube dirancang sebagai klien YouTube desktop yang cepat, bersih, tanpa iklan, dan tanpa telemetri.

## Data yang Disimpan Secara Lokal
Seluruh data aplikasi disimpan langsung di perangkat Anda (`%APPDATA%\MomoTube\` pada Windows, `~/.local/share/MomoTube/` pada Linux, atau folder `Data/` di sebelah aplikasi pada mode portable):

1. **Pengaturan (`settings.json`)**  
   Menyimpan tema, warna aksen, kualitas default, pengaturan SponsorBlock/DeArrow, filter konten, dan konfigurasi jaringan/proxy.
2. **Database Lokal (`momotube.db`)**  
   Menyimpan daftar langganan lokal, playlist, riwayat tontonan, riwayat pencarian lokal, dan (hanya jika Anda memilih untuk login) token OAuth atau cookie sesi YouTube.
3. **Cache Sementara**  
   Cache thumbnail dan skrip pemecah tantangan JavaScript (`yt-dlp/ejs`) yang dijalankan dalam sandbox terbatas.

> **Catatan keamanan akun:** Token/cookie login opsional disimpan di database lokal profil pengguna Anda. Jika Anda mengutamakan privasi maksimal atau menggunakan mode portable pada media bersama, gunakan MomoTube tanpa login — seluruh fitur langganan lokal, riwayat, dan playlist tetap bekerja penuh secara offline.

## Layanan Pihak Ketiga yang Dihubungi
MomoTube hanya menghubungi layanan yang diperlukan untuk fitur yang Anda gunakan:
- **YouTube / Google** (`youtube.com`, `googlevideo.com`, `i.ytimg.com`, `yt3.ggpht.com`, dan `accounts.google.com` saat login): untuk browsing, pencarian, dan pemutaran video.
- **SponsorBlock &amp; DeArrow** (`sponsor.ajay.app`, `dearrow-thumb.ajay.app`) — hanya mengirimkan potongan pendek hash SHA-256 ID video (bisa dimatikan di *Settings*).
- **Return YouTube Dislike** (`returnyoutubedislikeapi.com`) — mengambil perkiraan jumlah dislike video (bisa dimatikan di *Settings*).
- **Arsip Anotasi YouTube** (`storage.googleapis.com/biggest_bucket/annotations`) — mengambil anotasi video lama pra-2019 (bisa dimatikan di *Settings*).
- **GitHub** — hanya untuk pemeriksaan pembaruan (bisa dimatikan di *Settings*) serta unduhan opsional `yt-dlp`, `FFmpeg`, dan skrip `yt-dlp/ejs`.

## Tidak Ada Telemetri
MomoTube tidak menyertakan SDK analitik, pelacakan iklan, ataupun laporan crash otomatis ke server eksternal.

## Penafian Afiliasi
MomoTube adalah proyek independen dan **tidak berafiliasi** dengan YouTube maupun Google LLC.
