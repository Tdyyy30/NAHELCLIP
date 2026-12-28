# NAHELCLIP

Pustaka aset untuk edit klip Nahelclip. [Katalog aset](assets/index.json) mencantumkan lokasi, format, asal dan cara pakai.

| Aset | Pakai untuk |
| --- | --- |
| [Warung gorengan 8-bit](assets/visual/warung-gorengan/) | Potongan animasi 3,10 detik: lima gorengan, tagihan satu. Ada MP4, sprite, latar dan renderer. |
| [Total bayar Rp0](assets/visual/overlays/total-bayar-rp0.png) | Kartu nominal PNG transparan untuk ditumpuk di atas video. |
| [Kasir cekrek](assets/sfx/kasir-cekrek.wav) | Bunyi mekanis pendek saat struk keluar. |
| [Bonk kayu](assets/sfx/bonk-kayu.wav) | Aksen reaksi kecil, bukan pengganti tawa asli. |

**Alur aset:** cari di katalog ini dulu. Kalau perlu aset baru, cek izin pakai **dan** izin distribusi ulang, tes di edit, simpan versi bersih di `assets/`, lalu tambahkan entri ke katalog. Catat pembuat/sumber dan lisensi jika aset berasal dari pihak lain. Jangan commit footage streamer, crop muka, dialog, video hasil edit yang mengandung footage tersebut, atau audio meme tanpa izin redistribusi.

SFX di sini dibuat dari awal, bukan rekaman yang diambil dari soundboard. [Myinstants](https://www.myinstants.com/en/search/?name=meme) adalah referensi nuansa, bukan sumber WAV atau bukti lisensi.

**Bikin ulang WAV:** dua master mono PCM 48 kHz tersedia langsung di atas. Untuk regenerasi, salin [generator SFX](assets/sfx/generate.py) ke folder kerja terpisah, instal NumPy dan SciPy, lalu jalankan `python generate.py` di sana. Generator menulis ulang kedua WAV di sebelah skrip.
