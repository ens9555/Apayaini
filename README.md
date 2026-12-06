# 📲 WhatsApp Web Auto Sender

```
███╗   ███╗ █████╗ ███████╗███████╗███╗   ██╗███████╗
████╗ ████║██╔══██╗██╔════╝██╔════╝████╗  ██║██╔════╝
██╔████╔██║███████║███████╗█████╗  ██╔██╗ ██║███████╗
██║╚██╔╝██║██╔══██║╚════██║██╔══╝  ██║╚██╗██║╚════██║
██║ ╚═╝ ██║██║  ██║███████║███████╗██║ ╚████║███████║
╚═╝     ╚═╝╚═╝  ╚═╝╚══════╝╚══════╝╚═╝  ╚═══╝╚══════╝
```

Script Python untuk mengirim pesan lewat **WhatsApp Web** secara otomatis, dibuat oleh **MASENS**.

## ✨ Fitur

- Membuka WhatsApp Web dan login lewat scan QR (cukup **sekali**, sesi tersimpan).
- Meminta nomor tujuan lewat terminal/CMD.
- Otomatis membuka chat nomor tersebut.
- Mengirim isi file `pesansales.txt` (mendukung multi-baris dan emoji).
- Normalisasi nomor otomatis: `0812...` menjadi `62812...`.
- Tampilan terminal berwarna dengan banner MASENS.

## 📁 Struktur

```
.
├── kirim_wa.py              # Versi laptop/PC (Chrome tampil)
├── pesansales.txt           # Isi pesan yang akan dikirim
├── codespace/               # Versi GitHub Codespaces (headless)
│   ├── kirim_wa_codespace.py
│   ├── setup.sh
│   ├── requirements.txt
│   └── pesansales.txt
├── .gitignore
└── README.md
```

## 🖥️ Versi Laptop / PC

### Kebutuhan
- Python 3.8+ (centang **Add Python to PATH** saat instalasi)
- Google Chrome
- Koneksi internet

### Instalasi
```bash
pip install selenium
```

### Cara pakai
1. Edit `pesansales.txt` dengan isi pesan Anda.
2. Jalankan:
   ```bash
   python kirim_wa.py
   ```
3. Scan QR code di WhatsApp Web (hanya pertama kali).
4. Setelah muncul `[✔] Login berhasil.`, ketik nomor tujuan di terminal, lalu tekan **Enter**.
5. Pesan **langsung terkirim**. Kosongkan input untuk keluar.

Format nomor yang diterima: `081234567890`, `6281234567890`, atau `+62 812-3456-7890`.

## ☁️ Versi GitHub Codespaces

Karena Codespaces tidak punya layar, Chrome berjalan **headless** dan QR code disimpan sebagai gambar `qr.png`.

```bash
cd codespace
bash setup.sh                      # sekali saja: memasang Chrome + selenium
python kirim_wa_codespace.py
```

1. Buka file **`qr.png`** di panel file VS Code.
2. Scan dengan HP: **WhatsApp → Perangkat tertaut → Tautkan perangkat**.
3. Setelah login, masukkan nomor di terminal seperti biasa.

> Jika gambar QR tidak berubah, tutup lalu buka lagi `qr.png`.

## ⚙️ Pengaturan

| Hal | Lokasi |
|---|---|
| Isi pesan | `pesansales.txt` |
| Folder sesi login | `wa_profile/` (dibuat otomatis) |
| Selector kotak pesan | `XPATH_KOTAK_PESAN` di bagian atas script |
| User-Agent (versi Codespaces) | `USER_AGENT` di `kirim_wa_codespace.py` |

## 🛠️ Troubleshooting

| Masalah | Solusi |
|---|---|
| `ModuleNotFoundError: selenium` | Jalankan `pip install selenium` |
| `'pip' is not recognized` | Pakai `python -m pip install selenium` atau instal ulang Python dengan opsi PATH |
| QR diminta lagi padahal sudah login | Pastikan menjalankan dari folder yang sama dengan `wa_profile`, dan cek apakah perangkat tertaut sudah dikeluarkan dari HP |
| `Gagal membuka chat` | Nomor tidak terdaftar di WhatsApp, atau koneksi lambat |
| Kotak pesan tidak terdeteksi | WhatsApp mengubah tampilannya, perbarui `XPATH_KOTAK_PESAN` |
| Karakter kotak (`█ ╗`) rusak di CMD | Pakai Windows Terminal/PowerShell, atau ganti font ke Consolas/Cascadia Mono |
| Di Codespaces muncul "browser tidak didukung" | Perbarui nilai `USER_AGENT` ke versi Chrome yang lebih baru |

## 🔒 Keamanan

- **Jangan upload folder `wa_profile/`** ke GitHub. Isinya sesi login WhatsApp Anda, siapa pun yang memilikinya bisa mengakses akun Anda. `.gitignore` sudah mengecualikannya.
- Jangan upload `qr.png`, karena itu bisa dipakai untuk menautkan perangkat ke akun Anda.
- Di PC baru, jangan salin `wa_profile/`. Scan QR ulang saja.

Isi `.gitignore` yang disarankan:

```
wa_profile/
qr.png
pesansales.txt
__pycache__/
```

## ⚠️ Disclaimer

Tool ini **tidak resmi** dan tidak berafiliasi dengan WhatsApp atau Meta. Gunakan dengan bijak:

- Kirim hanya ke orang yang memang berhak menerima pesan Anda.
- Hindari pengiriman massal atau pesan spam, karena akun dapat dibatasi atau diblokir oleh WhatsApp.
- Pengguna bertanggung jawab penuh atas penggunaan tool ini. Penulis tidak bertanggung jawab atas kerugian atau pemblokiran akun.
- Pesan yang sudah terkirim tidak bisa dibatalkan oleh script, jadi pastikan nomor dan isi pesan sudah benar.

## 📄 Lisensi

© 2026 **MASENS**. All rights reserved.

Tambahkan file `LICENSE` (misalnya MIT) jika ingin mengizinkan orang lain memakai dan memodifikasi kode ini.
