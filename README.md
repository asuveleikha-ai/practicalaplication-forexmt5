# Practical Application - NIP-X
Neural Index - Intelligent Market - Publish X

Sistem observasi pasar untuk edukasi dan manajemen tempo / risiko.
Kita Market Intelligent, bukan penebak harga.

Kita baca akurat Forex Factory, bank sentral, MT5, MT4.
Saring hati-hati, sampaikan jelas, observasi dulu, baru bertindak.

## Sistem Tiga Ruang

**Ruang 1 - Neural Index, Lab Observasi**
Ruang kerja internal. Di sini kita catat angka asli: Previous, Forecast, Actual dari Forex Factory, dan harga sebelum dan sesudah di MT5.
Di sini kita catat struktur, Stochastic Oscillator, spread, level observasi, dan anomali.

**Ruang 2 - Intelligent Market, Ruang Kendali**
Ruang kendali milik pengelola. Di sini kita bisa ketik, bicara, rekam, dan live siaran langsung.
Ruang ini menerima observasi dari Ruang 1, lalu menyaring mana yang layak tayang.
Ruang ini tidak bisa diubah oleh publik.

**Ruang 3 - Publish X, Ruang Publik**
Ruang untuk publik, seperti media sosial lain. Publik bisa memakai, membaca, dan memberi komentar.
Komentar publik kembali ke Ruang 2 untuk disaring.
Publik tidak bisa mengubah observasi di Ruang 1.

## Tampilan: 2 Halaman Dalam 1 Layar

**Panel Kiri, 55 sampai 60 persen: Neural Index Aktif**
1. Fundamental dan Kalender
2. Grafik dan Indikator MT5
3. Log Sesi dan Anomali
4. Tombol Transfer Terkurasi

**Panel Kanan, 40 sampai 45 persen: Index Publish**
1. Ringkasan Sesi dan Topik Utama, 5 sampai 10 menit
2. Peta Skenario dan Batas Invalidasi
3. Pengingat Tempo per Trader
4. Peringatan Risiko dan Anomali

Data mentah tidak langsung bocor ke publik. Hanya ringkasan yang dipilih yang dikirim ke Panel Kanan, dengan status Draf vs Siap Publikasi.

## Checklist Per Zona Waktu

**Asia, sekitar 07:00 WIB:** Cek rilis Asia, catat struktur awal hari, rentang pembukaan, spread, Stochastic.
**Eropa, sekitar 14:00 sampai 15:00 WIB:** Cek apakah rentang Asia ditembus atau ditolak, perbarui level, cek spread saat pindah sesi, waspada false breakout.
**Amerika, sekitar 19:00 sampai 20:00 WIB:** Cek rilis AS, catat reaksi harga terhadap Actual, catat penutupan harian, siapkan ringkasan penutupan untuk arsip.

Satuan gerak: PIP untuk currency, Point untuk komoditas seperti XAU/USD.

## Aturan Invalidasi Skenario

Setiap skenario wajib punya syarat batal. Skenario batal bila:
1. Harga tembus level pembatas dan bertahan di baliknya sesuai tempo yang diacu
2. Actual menyimpang tajam dari Forecast / Previous sampai ubah ekspektasi arah
3. Stochastic dan struktur berbalik melawan skenario awal
4. Ada GAP, spread ekstrem, atau gerakan di atas 30 persen, langsung pindah ke mode peringatan dan observasi
5. Batas waktu sesi atau tempo sudah habis tanpa validasi

## Pengingat Tempo per Trader

**Scalper, tempo menit:** Fokus gerak mikro, spread, dan disiplin waktu. Cepat batal bila noise, spread melebar, atau spike rilis.
**Short Trader, tempo jam:** Fokus kelanjutan antar jam dan transisi sesi. Batal bila struktur antar jam patah.
**Middle Trader, tempo hari / penutupan harian:** Berpatokan pada struktur dan penutupan harian. Jangan batal hanya karena ayunan menit atau jam.

## Peringatan Risiko

Laporan ini hasil observasi dan pemetaan skenario untuk edukasi dan manajemen tempo / risiko.
Bukan rekomendasi transaksi pasti, bukan sinyal instan, bukan jaminan hasil.
Anomali seperti GAP, lonjakan atau kejatuhan ekstrem di atas 30 persen, dan pelebaran spread tidak wajar dicatat sebagai peringatan dan observasi, bukan ajakan entry.

## Cara Menjalankan

1. Install kebutuhan: `pip install -r requirements.txt`
2. Jalankan: `streamlit run streamlit_app.py`
3. Buka di browser, isi Panel Kiri, transfer terkurasi ke Panel Kanan, tandai Siap Publikasi, lalu bacakan dari Ruang 2.

## Struktur File

- `streamlit_app.py` - Aplikasi utama, 2 halaman dalam 1 layar
- `requirements.txt` - Daftar kebutuhan Python
- `Neural-Index-2026-12-13.md` - Contoh catatan internal Neural Index
- `Intelligent-Market-Report-Publik-2026-12-13.md` - Contoh laporan publik
- `README.md` - File ini

## Model Langganan

Install awal Rp 0. Sistem bisa tampil, siaran, dan berfungsi dengan 1 halaman observasi.
Paket aplikasi Rp 50.000 per bulan untuk eksekutif, trader, investor.
Lisensi pakai podcast / sistem Rp 200.000 per bulan.
Halaman atau layar tambahan Rp 20.000 per bulan per halaman.
Kolom kesimpulan publik Rp 20.000 per bulan.
Mascot karikatur: diam Rp 10.000 per bulan, bergerak Rp 15.000 per bulan, sudah termasuk foto atau logo custom.
Sponsor dan kerja sama: by kontrak terpisah, halaman observasi atau link hanya tampil bila sponsor berkontribusi.

## Keamanan

Tidak ada kunci akses, kredensial, atau catatan pribadi di area publik.
File deploy hanya berisi konten bisnis, teknikal, etis, dan publik.
