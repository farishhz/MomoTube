<p align="center">
  <img src="assets/logo.png" width="96" alt="Logo MomoTube: ikon iOS squircle kucing Momo dengan liontin kalung tombol play">
</p>

<h1 align="center">MomoTube</h1>

<h3 align="center">Klien YouTube Desktop native berbasis Rust (Windows &amp; Linux)</h3>

<p align="center">Tonton YouTube tanpa iklan dan tanpa pelacakan langsung di desktop. Dibangun native dengan antarmuka GPU (<b>GPUI</b>) dan pemutar <code>libmpv</code> — ringan, mulus, dilengkapi <b>SponsorBlock</b>, <b>DeArrow</b>, <b>Return YouTube Dislike</b>, Mode Musik, serta langganan lokal tanpa wajib login.</p>

<p align="center">
  <a href="https://github.com/farishhz/MomoTube/releases/latest"><b>Unduh Desktop v1.0.7</b></a>
  &nbsp;·&nbsp;
  <a href="#fitur">Fitur Desktop</a>
  &nbsp;·&nbsp;
  <a href="#android">Android (Soon)</a>
  &nbsp;·&nbsp;
  <a href="#pasang-dan-build">Build Sendiri</a>
  &nbsp;·&nbsp;
  <a href="#spesifikasi">Spesifikasi</a>
  &nbsp;·&nbsp;
  <a href="#privasi">Privasi</a>
  &nbsp;·&nbsp;
  <a href="PRIVACY.md">Kebijakan Privasi</a>
</p>

<p align="center">
  <img src="docs/badges/platform.svg" height="20" alt="Platform Windows dan Linux">
  <img src="docs/badges/engine.svg" height="20" alt="Engine Rust + GPUI">
  <img src="docs/badges/video.svg" height="20" alt="Pemutar video libmpv Native">
  <img src="docs/badges/license.svg" height="20" alt="Lisensi MIT">
</p>

<p align="center">
  <img src="docs/media/showcase-banner.png" width="920" alt="MomoTube Showcase: Beranda bebas iklan, pemutar libmpv 4K dengan live chat, SponsorBlock, Stats for Nerds, dan 7 variasi ikon Momo iOS">
</p>

<p align="center"><sub>Gratis 100% &nbsp;·&nbsp; Windows 10/11 &amp; Linux (x64) &nbsp;·&nbsp; Tanpa Iklan &nbsp;·&nbsp; Tanpa Wajib Akun &nbsp;·&nbsp; Tanpa Telemetri</sub></p>

<p align="center"><sub>Mendukung mode instalasi per-user maupun mode portable (<code>portable.txt</code>) agar seluruh pengaturan, riwayat, dan langganan tetap aman saat berpindah perangkat.</sub></p>

---

## Fitur

### Pemutar native GPU &amp; streaming tanpa iklan

<p align="center">
  <img src="docs/screenshots/live.png" width="880" alt="Pemutar video native MomoTube dengan live stream dan live chat real-time">
</p>

MomoTube memutar aliran video dan audio secara langsung lewat **`libmpv`** dan merender seluruh antarmuka di GPU dengan **GPUI** — bukan pembungkus browser Electron yang boros RAM. Karena aliran video diputar langsung, iklan pre-roll, mid-roll, overlay, hingga kartu promosi di Beranda, Pencarian, maupun Shorts tidak pernah dimuat.

* **Kualitas hingga 8K &amp; Hardware Decoding:** Pilih preferensi codec (**AV1**, **VP9**, atau **H.264**), label `60fps`/`50fps`, *enhanced bitrate*, **Volume Normalization** otomatis, **A-B Repeat** untuk mengulang bagian video tertentu, pengatur rasio layar ultrawide (`Auto`, `21:9`, `18:9`, `32:9`, `Zoom`, `Stretch`), kontrol kecepatan hingga `2×` tahan tombol `Space`, serta langkah per-frame (`,` / `.`).
* **Multitasking Nyaman:** Buka video di tab latar belakang (`Ctrl+Klik` / klik tengah), aktifkan **Independent Tab Playback** (hingga 3 tab memutar sekaligus), mode **Theater**, **Picture-in-Picture** mengambang di atas jendela lain, **Minimize to Tray**, opsi hentikan video alih-alih mini-player, serta mode **Audio Only** hemat kuota.
* **Skala Antarmuka, Incognito &amp; Multi-Akun:** Atur skala antarmuka `50–150%` (`Ctrl` + `+`/`-`/`0`), **Smooth Scrolling**, **Mode Incognito** tanpa perlu logout, serta perpindahan cepat antar-akun langsung dari menu avatar.

### SponsorBlock, DeArrow &amp; Return YouTube Dislike bawaan

<p align="center">
  <img src="docs/screenshots/sponsorblock.png" width="880" alt="Pengaturan SponsorBlock, DeArrow, dan filter bebas distraksi di MomoTube">
</p>

* **SponsorBlock Terintegrasi:** Lewati segmen sponsor, promosi mandiri, intro, outro, pengingat subscribe, maupun *filler* secara otomatis, minta konfirmasi, atau sekadar tandai di seek bar dengan label interaktif. Mendukung ID privat SponsorBlock dan statistik kontribusi.
* **DeArrow &amp; Return YouTube Dislike:** Ganti judul dan thumbnail *clickbait* secara otomatis dengan versi komunitas DeArrow, serta tampilkan estimasi jumlah dislike langsung di bawah pemutar.
* **Bebas Distraksi:** Sembunyikan Shorts, live stream, video khusus member, komentar, rekomendasi, jumlah tayangan, atau blokir kanal dan kata kunci tertentu dari seluruh feed.

### Pencarian cepat, Mode Musik, Cast over LAN &amp; Unduhan

<p align="center">
  <img src="docs/screenshots/search.png" width="880" alt="Halaman pencarian cepat MomoTube dengan filter, saran pencarian, dan hasil instan">
</p>

* **Mode Musik &amp; Equalizer:** Putar mix musik dengan bar pemutar bawah ala YouTube Music, tampilan *Now Playing*, preset equalizer (`flat`, `bass`, `voice`, `treble`, `warm`), dan kontrol media sistem (Windows SMTC / Linux MPRIS).
* **Unduh Video, Audio &amp; Transkrip:** Unduh video hingga 4K, format **MP4 (H.264 + AAC)** siap tonton di TV, audio saja, atau simpan transkrip `.txt` dan subtitle `.srt`. Mendukung unduh `yt-dlp` dan `FFmpeg` langsung dari dalam aplikasi (*Settings → Downloads*) dengan verifikasi SHA-256.
* **Cast over LAN &amp; Userscript Browser:** Kirim tautan YouTube dari HP di jaringan Wi-Fi yang sama lewat tautan sementara ber-token (*Settings → Cast over LAN*), atau buka video dari browser langsung ke MomoTube via skema `momotube://` dan [userscript/momo-tube.user.js](userscript/momo-tube.user.js).

### Kustomisasi penuh &amp; Stats for Nerds

<p align="center">
  <img src="docs/screenshots/settings.png" width="880" alt="Halaman pengaturan tema, aksen warna, bahasa, dan jaringan di MomoTube">
</p>

<p align="center">
  <img src="docs/screenshots/stats.png" width="600" alt="Panel Stats for Nerds MomoTube menampilkan resolusi, codec, bitrate, dan status buffer">
</p>

* **Tema &amp; Ikon Dinamis:** Mode gelap, terang, atau ikuti sistem dengan 7 pilihan warna aksen yang otomatis menyelaraskan warna ikon **Momo** di jendela, taskbar, dan shortcut desktop.
* **Kontrol Jaringan:** Dukungan proxy HTTP/SOCKS menyeluruh (browsing, pemutaran, unduhan, dan login), mode paksa IPv4, serta pemilihan klien pemutaran untuk menghindari kendala jaringan ISP.
* **Langganan Lokal &amp; Opsional Akun:** Kelola langganan, riwayat tonton, dan playlist sepenuhnya secara lokal di SQLite — impor dari YouTube Takeout, NewPipe, FreeTube, atau OPML. Jika ingin sinkronisasi feed dan riwayat YouTube, tersedia login Google opsional lewat TV device flow maupun profil browser sementara yang langsung dihapus setelah selesai.

---

<a id="android"></a>
## MomoTube untuk Android *(Segera Hadir — Upcoming Preview)*

> **Status: Coming Soon / Upcoming Preview** — Versi Android saat ini masih dalam tahap pengembangan dan penyempurnaan akhir (belum dirilis publik). Di bawah ini adalah pratinjau antarmuka yang sedang disiapkan. Saat ini rilis publik tersedia untuk **MomoTube Desktop v1.0.7** di halaman [Releases](https://github.com/farishhz/MomoTube/releases/latest).

<p align="center">
  <img src="docs/media/android-showcase.png" width="900" alt="Pratinjau MomoTube Android (Coming Soon): Beranda OLED, Shorts Instan, Pemutar Native, dan Tab Anda">
</p>

<table>
<tr>
<td align="center" width="16.6%"><img src="docs/screenshots/android-home.png" alt="Preview Beranda Android"><br><sub><b>Beranda</b></sub></td>
<td align="center" width="16.6%"><img src="docs/screenshots/android-shorts.png" alt="Preview Shorts Android"><br><sub><b>Shorts Instan</b></sub></td>
<td align="center" width="16.6%"><img src="docs/screenshots/android-player.png" alt="Preview Pemutar Android"><br><sub><b>Pemutar + RYD</b></sub></td>
<td align="center" width="16.6%"><img src="docs/screenshots/android-you.png" alt="Preview Tab Anda Android"><br><sub><b>Tab Anda</b></sub></td>
<td align="center" width="16.6%"><img src="docs/screenshots/android-search.png" alt="Preview Pencarian Android"><br><sub><b>Pencarian + Filter</b></sub></td>
<td align="center" width="16.6%"><img src="docs/screenshots/android-channel.png" alt="Preview Profil Kanal Android"><br><sub><b>Profil Kanal</b></sub></td>
</tr>
</table>

* **Rencana Fitur Android (Upcoming):** Antarmuka OLED 60 FPS berbasis Rust + Slint (Skia GPU) dengan foto profil kanal asli, chip kategori geser, menu `⋮`, dock `Home | Shorts | Subscriptions | You`, Shorts instan dengan animasi swipe, pemutar Auto-Landscape + Floating Mini-Player + PiP, Chapter interaktif, Autocomplete, SponsorBlock, DeArrow, dan Return YouTube Dislike.

---

## Ringan &amp; siap pakai

<table>
<tr>
<td align="center" width="25%"><h3>Rust + GPUI</h3>Antarmuka native dirender GPU, tanpa beban Electron</td>
<td align="center" width="25%"><h3>Windows &amp; Linux</h3>Desktop portable siap pakai (Android segera hadir)</td>
<td align="center" width="25%"><h3>All-in-One</h3>SponsorBlock, DeArrow, RYD, PiP, Mode Musik &amp; Unduhan</td>
<td align="center" width="25%"><h3>0</h3>Iklan, pelacak analitik, telemetri, atau biaya langganan</td>
</tr>
</table>

<a id="pasang-dan-build"></a>
## Pasang &amp; Build Sendiri

<img src="docs/brand/momo-peek.png" width="190" align="right" alt="Momo maskot MomoTube dengan liontin kalung tombol play">

### Build dari Source (Windows 10/11 x64)

Prasyarat yang dibutuhkan:
1. **Rust 1.85+** (edisi 2024) — pasang dari [rustup.rs](https://rustup.rs) atau lewat `winget install Rustlang.Rustup`.
2. **Visual Studio Build Tools / Community 2022** — aktifkan workload *Desktop development with C++* beserta **Windows 10/11 SDK** (menyediakan `fxc.exe` untuk kompilasi shader GPUI pada build rilis).
3. **`libmpv-2.dll`** — unduh arsip `mpv-dev-x86_64` dari rilis [shinchiro/mpv-winbuild-cmake](https://github.com/shinchiro/mpv-winbuild-cmake/releases) lalu letakkan `libmpv-2.dll` ke dalam folder `third_party/mpv/`.
4. *(Opsional)* **`yt-dlp`** &amp; **`FFmpeg`** — dapat dipasang manual di `PATH` atau diunduh otomatis dari dalam menu *Settings → Downloads*.

Jalankan perintah build:

```powershell
cargo build --release --locked
```

Hasil kompilasi tersedia di `target\release\momotube.exe`. Untuk menjalankannya di folder terpisah, salin `libmpv-2.dll` berdampingan dengan `momotube.exe`.

> **Mode Portable:** Buat berkas kosong bernama `portable.txt` di sebelah `momotube.exe` agar seluruh database, pengaturan, dan unduhan disimpan di folder `Data` di samping aplikasi (tidak menulis ke `%APPDATA%`).

#### Membuat Installer Windows (Opsional)

Pasang [Inno Setup 6](https://jrsoftware.org/isinfo.php), pastikan `third_party\mpv\libmpv-2.dll` dan `third_party\vulkan\vulkan-1.dll` tersedia, lalu jalankan:

```powershell
ISCC.exe /DAppVersion=1.0.7 installer\momotube.iss
```

Installer akan dihasilkan di folder `dist\MomoTube-1.0.7-setup.exe`.

### Build di Linux (x86_64)

Pasang dependensi pengembangan sistem (seperti pada [`.github/workflows/linux.yml`](.github/workflows/linux.yml)) dan paket `libmpv`, lalu jalankan:

```sh
cargo build --release --locked
```

<br clear="all">

---

<a id="spesifikasi"></a>
## Spesifikasi

| Parameter | Detail |
|---|---|
| Nama Aplikasi | **MomoTube** (`momotube`) |
| Versi | `1.0.7` |
| Bahasa &amp; UI Engine | Rust (Edition 2024) + GPUI (GPU-accelerated) |
| Mesin Pemutar Video | `libmpv` (dimuat dinamis saat runtime) |
| Kompatibilitas OS | Windows 10 / 11 (x64), Linux (x86_64) · *(Android: Segera Hadir)* |
| Lokasi Data Lokal | `%APPDATA%\MomoTube\` (Windows) · `~/.local/share/MomoTube/` (Linux) · `./Data/` (Mode Portable) |
| Skema Tautan | `momotube://open?url=<tautan-youtube>` |
| Penyimpanan Lokal | SQLite (`momotube.db`) + JSON (`settings.json`) |
| Lisensi | [MIT License](LICENSE) |

### Struktur Proyek

```text
src/
  api/        Klien Innertube, ekstraktor stream, login opsional, SponsorBlock/DeArrow/RYD
  player/     Binding libmpv, kontroler pemutar, UI pemutar, local streaming proxy
  ui/         Shell aplikasi, halaman (Home, Watch, Shorts, Library, Settings), PiP, ikon aksen
  downloads.rs Pengelola unduhan (yt-dlp & fallback native) serta ekspor transkrip
  feed.rs     Builder feed langganan lokal
  import.rs   Impor & ekspor (Takeout, NewPipe, FreeTube, OPML, backup penuh)
  store.rs    Penyimpanan lokal SQLite & pengaturan JSON
mobile/
  android/    Aplikasi Android native (Rust + Slint Skia GPU, SponsorBlock, DeArrow, RYD)
```

---

<a id="privasi"></a>
## Privasi &amp; Penyimpanan Data

* **Gratis &amp; tanpa wajib akun:** Seluruh fitur utama (nonton bebas iklan, langganan lokal, riwayat, playlist, PiP, unduhan, SponsorBlock, DeArrow, RYD) berfungsi penuh tanpa login.
* **Data tetap di perangkatmu:** Pengaturan disimpan di `settings.json` dan database lokal di `momotube.db`. Tidak ada analitik, crash reporter tersembunyi, atau server pelacak pihak ketiga. Selengkapnya di [PRIVACY.md](PRIVACY.md).
* **Penafian:** MomoTube adalah proyek independen dan **tidak berafiliasi** dengan YouTube maupun Google LLC.

---

<a id="faq"></a>
## FAQ

<details>
<summary><b>Mengapa Windows SmartScreen menampilkan peringatan saat pertama kali menjalankan binary hasil build atau installer?</b></summary>
<br>

Peringatan SmartScreen muncul secara normal pada aplikasi desktop open-source yang belum ditandatangani sertifikat EV berbayar. Jika kamu membangun sendiri dari source code di PC ini dengan `cargo build --release`, kamu bisa menjalankannya dengan tenang.
</details>

<details>
<summary><b>Apakah harus login akun Google untuk memakai MomoTube?</b></summary>
<br>

Tidak. Kamu bisa mengikuti kanal secara lokal, membuat playlist, menyimpan riwayat tontonan, dan mengimpor daftar langganan dari YouTube Takeout / NewPipe / FreeTube tanpa pernah login.
</details>

<details>
<summary><b>Bagaimana cara mengunduh video di atas resolusi 360p atau format MP4 1080p/4K?</b></summary>
<br>

Unduhan resolusi tinggi membutuhkan `yt-dlp` dan `FFmpeg` untuk menggabungkan aliran video &amp; audio. Kamu bisa memasangnya lewat package manager, atau klik tombol unduh otomatis di *Settings → Downloads* (berkas diverifikasi otomatis dengan checksum SHA-256).
</details>

<details>
<summary><b>Bagaimana cara mengaktifkan mode portable (misalnya untuk flashdisk)?</b></summary>
<br>

Buat file kosong bernama `portable.txt` di folder yang sama dengan `momotube.exe` dan `libmpv-2.dll`. MomoTube akan menyimpan seluruh pengaturan, database, dan riwayat di folder `Data` di samping aplikasi.
</details>

---

<p align="center"><sub>© 2026 MomoTube · Klien YouTube native berbasis Rust untuk Desktop &amp; Android.</sub></p>
