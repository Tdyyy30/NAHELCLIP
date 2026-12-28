# Warung gorengan · templat pixel 9:16

Lima gorengan terbang ke kantong. Koin berpindah tangan, penghitung menunjukkan lima, struknya justru **BAYAR 1**. Video siap pakai 3,10 detik, 30 fps, tanpa audio dan subtitle. Dua tokoh di versi publik adalah sprite fiktif; tidak ada potongan wajah asli.

- [Video siap pakai](warung-pixel.mp4) · [pratinjau](preview.png)
- [Latar kosong](latar-warung.png) · [tiga sprite gorengan transparan](gorengan-sprites.png)
- [Renderer Python](render.py), grid 216 × 384. Instal Pillow serta FFmpeg dengan encoder libx264, lalu jalankan di folder ini:

```sh
python render.py warung-1080.mp4 --width 1080
python render.py warung-tanpa-kepala.mp4 --width 1080 --headless
python render.py struk.png --frame 75 --width 1080
```

Jika punya izin dari pemilik aset, ganti kepala hanya di perangkat edit: `python render.py lokal.mp4 --width 1080 --buyer pembeli.png --seller penjual.png`. PNG harus bertransparansi dan sudah di-crop. Jangan commit PNG wajah, suara, atau hasil render personal itu ke repo publik.
