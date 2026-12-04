# Panduan Kontribusi — MomoTube

Terima kasih tertarik mengembangkan **MomoTube**. Perbaikan bug, fitur baru, optimasi performa, dan terjemahan selalu terbuka.

## Build & Pengujian

Lihat bagian [Pasang & Build Sendiri](README.md#pasang-dan-build) di `README.md`. Ringkasnya, siapkan Rust 1.85+ dan `libmpv-2.dll` di `third_party/mpv/` (Windows) atau paket `libmpv` sistem (Linux), lalu jalankan:

```sh
cargo build --release --locked
cargo test --release --locked
```

## Pedoman Perubahan

- **Satu perubahan fokus per Pull Request.** Pisahkan perbaikan bug dan fitur baru agar mudah ditinjau.
- **Uji langsung di aplikasi.** Pastikan UI dan pemutaran video benar-benar berjalan baik, bukan sekadar lulus kompilasi.
- **Sertakan tangkapan layar** untuk perubahan visual atau antarmuka.
- **Ikuti gaya kode proyek.** Jalankan `cargo fmt` dan gunakan ulang komponen bersama di `src/ui/widgets.rs` serta `src/ui/mod.rs`.
- **Minimalkan dependensi baru** dan pastikan `Cargo.lock` selalu mutakhir.
- **Regenerasi ikon bila mengubah SVG:** jalankan `python tools/accent_icons.py` jika mengubah `assets/logo.svg`.

## Yang Tidak Diterima

- Telemetri, analitik, pelacakan, atau pengiriman data pengguna ke server baru tanpa alasan jelas.
- Kode yang di-obfuscate atau tidak dapat dibaca.
- Perubahan pada alur login, cookie, atau riwayat tontonan yang mengirim data akun ke luar YouTube.

## Lisensi

Proyek ini dirilis di bawah [MIT License](LICENSE).
