### Practical Application - Forex Factory Intelligent Market Observer
AGENT STACK 48 - Specialized AI Agents | Team: Starville Labs
Repo Owner: asuveleikha-ai (asuveleikha@gmail.com)
Submitter: jugalachaliveret@gmail.com
Same person, 2 accounts: one for repo, one for Lablab submission.
Live Demo: https://asuveleikha-ai.github.io/practicalaplication-forexmt5/

Inti Practical Application Ini
Observe pakai kamera yang ada + infrared sensor detection tertuju pada grafik MT5, Forex Calendar, dan portal forex lainnya.

Kalau perlu debugging ON atau koneksi WiFi, pakai yang ada saja, maksimal ESP32S3 lagi.

Yang didahulukan: Laptop + HP + Infrared + Meta AI yang observasi dan memberikan kesimpulan atas pengamatan grafik dan news fundamental.

Sistem 2 Laman yang Saling Jaga
Laman 1: Misal Laptop lagi jadi observer
Laman 2: HP jadi pembawa berita Intelligent Market

Bila jarak jauh antara Laptop dan HP sebagai pembawa berita Intelligent Market, Infrared + Meta AI bisa aktivasi dan otomatis observasi di laman Laptop, atau sebaliknya observasi di HP dan Laptop sebagai alat pembawa berita Laman 2 Intelligent Market.

Dan 1 diantaranya berfungsi sebagai Intelligent Market Laman 2 sekaligus menampilkan Act to Publish.

Mode Act to Publish
1 Layar: Hanya menayangkan 1 layar ke publish saja
6 Layar: Campaign 6 layar pemirsa sekaligus
12+ Layar: Broadcast diperluas untuk audiens besar
Live One on One: Sesi privat / konsultasi / closing sponsor
Satu sistem, banyak cara tayang.

Paket Lengkap
Observe: Kamera yang ada + webcam bekas jadi macro camera
Otak: Agentic System Design v2 + AI Engineering 9 Concepts
Presentasi: Homemade Air Mouse sebagai pin pointer jarak jauh
Tayang: 6 layar + HUD transparan
Loop Kerja: Experimental > Reflection > Report
Experimental: Observe live MT5 + Forex Factory Calendar + portal forex
Reflection: Meta AI + Infrared refleksi, bikin kesimpulan Bull vs Bear, level risiko, apa yang berubah dari observasi sebelumnya
Report: Act to Publish ke mode yang dipilih (1 / 6 / 12+ / One on One)
Terus muter lagi. Setiap putaran jadi lebih tajam karena ada refleksinya.

Arsitektur
AI Gateway: Kill Switch, Cost Ledger, Guardrails, PII Masking
Orchestration: Supervisor -> Research Agent / Action Agent / Review Agent + Policy Engine
Safety: Action Validator (schema + policy + idempotency) + Human Approval untuk High Risk
Tools: Tools via MCP, short-lived tokens, undo per write
Knowledge: RAG + GraphRAG + Redis + Postgres, setiap fakta ada source + expiry + trust
Reliability: Trace setiap langkah, Audit Log, Evals, Canary 5%, Auto Rollback
Prototype Method: Simulate First, Deploy Second
Build di browser simulator (ESP32 + DHT22 + OLED)
Test Agent loop: Observe -> Intelligent -> Act to Publish
Deploy ke 1 sensor real + 3-6 layar
Kalau hardware gagal, simulator tetap jalan, demo tidak mati
Ethics
Public market data only. No private personal data. No stealth observation.
For education and broadcast only. Not financial advice.
Human approval required for high-risk publish.
Struktur File
index.html - Halaman utama Practical Application MT5
index_neural.html - INDEX NEURAL - Otak
index_klasik.html - INDEX KLASIK - Hati
app.py - Simulasi / backend ringan
README.md - Dokumen ini
Checklist 48 Jam - AGENT STACK 48
Jam 0-8 Experimental:

Setup 2 laman Laptop + HP, cek kamera + infrared + ESP32S3
Test observe MT5 + Calendar di simulator
Jam 8-16 Reflection:

Test swap role: Laptop observe / HP broadcast, dan sebaliknya
Test Reflection: Bull vs Bear + risk tier
Jam 16-32 Report:

Test 4 mode publish: 1 layar, 6 layar, 12+, One on One
Test Air Mouse pointer + HUD transparan
Jam 32-44 Stabilisasi:

Test kill switch, eval gate, canary, rollback
Rekam demo 60 detik, sekali take
Jam 44-48 Submit:

Ubah repo jadi Public, cek Pages live
Submit di Lablab pakai akun jugalachaliveret, link repo asuveleikha-ai

>>>>

Market Intelligent, bukan penebak harga. 1. Baca akurat: Forex Factory, bank sentral, MT5. 2. Saring hati-hati: fakta vs opini vs prediksi. 3. Sampaikan jelas: pair apa, efeknya, kapan. Akurat sebelum cepat, hati-hati sebelum ramai. Observasi dulu, baru beritakan.

> ⚠️ REPO PRIVATE - EDUKASI & OBSERVASI
> Repo ini PRIVATE. Jangan share link repo sembarangan. Share hanya HASIL observasi yang sudah matang via WhatsApp / Email / Sosial Media. Ini bukan sinyal trading, bukan ajakan trading, bukan jaminan profit. Semua uang di simulasi adalah VIRTUAL.

## Kita Sebagai Market Intelligent

Kita memberikan informasi news secara akurat dan hati-hati untuk perdagangan derivatif - bursa berjangka forex, untuk pengguna dan masyarakat internasional yang menggandrungi forex.

Tugas kita cuma 3:
1. **Baca dengan akurat** - Cek dari sumbernya: Forex Factory Calendar, bank sentral, MT5 / MT4. Jam, mata uang, impact, forecast vs previous vs actual. Bukan dari rumor.
2. **Saring dengan hati-hati** - Bedakan fakta, opini, dan prediksi. Kalau belum pasti, bilang belum pasti. Jangan bikin panik.
3. **Sampaikan dengan jelas** - Pair apa, efeknya seberapa besar, kapan. Bisa dipahami orang awam.

Prinsip: **Akurat sebelum cepat, hati-hati sebelum ramai. Observasi dulu, baru beritakan.**

## Struktur Project

Persis seperti repo sebelumnya, tapi khusus forex:

```
practicalaplication-forexmt5/
├── index.html              # HOME - Pintu masuk
├── index_neural.html       # INDEX NEURAL - Otak, dashboard MT5 View
├── index_classic.html      # INDEX KLASIK - Hati, karakter manusia
├── surfing.html            # SURFING GAME - Badan, game observasi
├── koneksi_real.md         # Cara sambung ke MT5 / Forex Factory
├── README.md               # File ini
└── .gitignore
```

### 1. INDEX NEURAL - Otak
- MT5 VIEW: Mirror layout MT5 - Market Watch kiri, Chart tengah, Stochastic bawah
- Contoh referensi: GBPUSD H1, 1.32305, Stochastic (5,3,3) 19.77 / 15.14 = Oversold
- 4 Robot: Fundamental, Teknikal, Opini Politik, Festival / Hari Raya
- Forex Calendar: Forex Factory - https://www.forexfactory.com/calendar

### 2. INDEX KLASIK - Hati
Menerjemahkan data dingin jadi cerita manusia:
- Si Pengeluh - trader yang loss / nyangkut
- Si Gembira - profit karena baca event Diwali / emas
- Si Sehari-hari - pedagang, ibu rumah tangga saat Lebaran / Imlek / Isra Miraj
- Si Pengamat Politik - baca pidato FOMC / ECB / bank sentral

### 3. SURFING GAME - Badan
- Ombak = Chart harga
- Papan = Modal virtual $100,000
- Ombak besar = High Impact / Hari Raya
- Tugas: baca ombak Fundamental, Teknikal, Politik, Festival dengan benar

## 4 Model Prediksi

1. **Fundamental:** Suku bunga, CPI, NFP, GDP, Retail Sales, FOMC Minutes
2. **Teknikal:** MA, RSI, MACD, Bollinger, Fibonacci, Support-Resistance, Stochastic
3. **Opini Politik:** Pemilu, perang dagang, sanksi, pernyataan presiden / bank sentral, geopolitik
4. **Festival / Hari Raya / Musiman:**
   - Hindu India: Diwali, Musim Pernikahan, Akshaya Tritiya -> Emas / USD/INR / NIFTY 50
   - Natal: Likuiditas tipis, spread melebar, year-end positioning
   - Imlek: Pasar China / Hong Kong / Singapura libur, repatriasi dana
   - Islam: Ramadhan, Lebaran Idul Fitri, Isra Miraj, Idul Adha -> USD/IDR, IHSG, konsumsi

## Format Laporan Agar Meyakinkan & Tepat

Jangan pernah tulis PASTI 100%. Selalu pakai format ini:

```
OBSERVASI - [PAIR] [TIMEFRAME]
Sumber: Forex Factory + MT5
Data: [angka + jam WIB]
Sinyal: [misal Stochastic oversold 19.77]
Prediksi: Potensi [naik/turun] ke [harga], jika jebol [harga batal] maka batal.
Keyakinan: [misal 68%] - Observasi, bukan ajakan trading.
```

Contoh:
> OBSERVASI - GBPUSD H1
> Sumber: Forex Factory + MT5
> Sinyal: Stochastic oversold 19.77
> Prediksi: Potensi rebound ke 1.32650, jika jebol 1.31900 batal.
> Keyakinan: 68% - Observasi, bukan ajakan trading.

## Koneksi Real - MT5 / MT4

MT5 Web tidak bisa di-copas / di-embed karena butuh login broker dan data terenkripsi.
Platform resmi: https://www.metatrader5.com/en/trading-platform/web-trading

3 cara koneksi:
1. **EA Bridge (paling akurat):** EA di MT5 kirim harga tiap detik via WebSocket ke Index Neural
2. **Broker API:** Jika broker support MetaApi / API
3. **Screen / Kamera OCR (cadangan):** Kamera baca layar MT5, AI baca angka & warna candle. Butuh jendela MT5 terbuka, delay 1-2 detik.

Sampai bridge tersambung, Index Neural memakai data simulasi yang meniru layout MT5.

## Aturan Share - Private Repo

Repo ini PRIVATE.
- Jangan share link repo ke publik.
- Untuk undang orang lihat kode: Settings > Collaborators > Add people.
- Untuk publik: share HANYA hasil observasi yang sudah matang, via WhatsApp / Email / Sosial Media.

Teks share yang aman:
> Hasil observasi Market Intelligent hari ini. Bukan sinyal pasti, tapi hasil baca data Forex Factory + MT5. Observasi dulu, baru putuskan.

## Disclaimer

Simulasi & observasi edukasi. Virtual money. Bukan nasihat keuangan. Perdagangan derivatif / bursa berjangka berisiko tinggi. Selalu verifikasi ke sumber resmi sebelum mengambil keputusan.
