"""
market.py — Index Classic VIRA MID (Laman 2)
Ruang observasi dan validasi host. Tidak langsung tayang ke publik.

Fungsi utama sesuai nama tombol di layar:
- transfer_terkurasi_ke_index_publish()
- tandai_siap_publikasi()

Dipakai dari app.py:
    from market import tampilkan_index_classic
    tampilkan_index_classic()
"""

from datetime import datetime

import streamlit as st


# ---------------------------------------------------------------
# FUNGSI TOMBOL PYTHON
# ---------------------------------------------------------------
def transfer_terkurasi_ke_index_publish():
    """Tombol: Transfer Terkurasi ke Index Publish ->

    Memindahkan Ringkasan Yang Dipilih Untuk Di Transfer (Kurasi)
    dari panel kiri ke Ringkasan Sesi & Topik Utama di panel kanan.
    Hasilnya tetap Draf, belum tayang ke audience.
    """
    ringkasan = st.session_state.get("ringkasan_kurasi", "").strip()
    if ringkasan:
        st.session_state["ringkasan_sesi"] = ringkasan
    st.session_state["status_publish"] = "Draf"
    st.session_state["pesan_transfer"] = (
        "Terkirim ke Panel Kanan sebagai Draf. Cek dulu sebelum tayang."
    )


def tandai_siap_publikasi():
    """Tombol: Tandai Siap Publikasi

    Izin host bahwa draf panel kanan sudah dicek dan boleh
    dibacakan / dibagikan manual ke Laman 3 Index Publish.
    Tidak menayangkan otomatis ke audience.
    """
    st.session_state["status_publish"] = "Siap Publikasi"
    st.session_state["pesan_transfer"] = (
        "Siap Publikasi. Sekarang boleh dibacakan di Ruang 2 Intelligent Market "
        "dan dibagikan manual ke Laman 3 Index Publish."
    )


def buat_teks_draft():
    """Susun isi panel kiri + kanan jadi teks catatan pengingat ilmu."""
    s = st.session_state
    baris = [
        "# Draf Index Classic VIRA MID",
        f"Waktu: {datetime.now():%Y-%m-%d %H:%M} WIB",
        f"Status: {s.get('status_publish', 'Draf')}",
        "",
        "## 1. Fundamental & Kalender",
        s.get("fundamental_kalender", ""),
        "",
        "## 2. Grafik & Indikator MT5",
        s.get("grafik_mt5", ""),
        "",
        "## 3. Log Sesi & Anomali",
        s.get("log_anomali", ""),
        "",
        "## 4. Ringkasan Yang Dipilih Untuk Di Transfer (Kurasi)",
        s.get("ringkasan_kurasi", ""),
        "",
        "## Ringkasan Sesi & Topik Utama",
        s.get("ringkasan_sesi", ""),
        "",
        "## Peta Skenario & Batas Invalidasi",
        s.get("peta_skenario", ""),
        "",
        "## Pengingat Tempo per Trader",
        s.get("pengingat_tempo", ""),
        "",
        "## Peringatan Risiko & Anomali",
        s.get("peringatan_risiko", ""),
        "",
        "Observasi edukasi, bukan sinyal, bukan janji profit.",
    ]
    return "\n".join(baris)


# ---------------------------------------------------------------
# TAMPILAN INDEX CLASSIC (sama seperti screenshot Streamlit)
# ---------------------------------------------------------------
def tampilkan_index_classic():
    if "status_publish" not in st.session_state:
        st.session_state["status_publish"] = "Draf"

    kiri_info, kanan_info = st.columns(2)
    kiri_info.info("Ruang ini untuk observasi dan validasi. Tidak langsung tayang ke publik.")
    status = st.session_state["status_publish"]
    if status == "Siap Publikasi":
        kanan_info.success("Status: Siap Publikasi | Boleh dibagikan manual ke Laman 3.")
    else:
        kanan_info.warning("Status: Draf | Cek dulu, jangan tayang kalau masih Draf.")

    kiri, kanan = st.columns(2)

    with kiri:
        st.text_area(
            "1. Fundamental & Kalender (Previous, Forecast, Actual)",
            key="fundamental_kalender",
            height=110,
        )
        st.text_area(
            "2. Grafik & Indikator MT5 (PIP untuk currency, Point untuk komoditas)",
            key="grafik_mt5",
            height=110,
        )
        st.text_area(
            "3. Log Sesi & Anomali (GAP / di atas 30% = Peringatan)",
            key="log_anomali",
            height=110,
        )
        st.text_area(
            "4. Ringkasan Yang Dipilih Untuk Di Transfer (Kurasi)",
            key="ringkasan_kurasi",
            height=110,
        )
        st.button(
            "Transfer Terkurasi ke Index Publish ->",
            on_click=transfer_terkurasi_ke_index_publish,
        )

    with kanan:
        st.text_area(
            "Ringkasan Sesi & Topik Utama (5-10 menit)",
            key="ringkasan_sesi",
            height=110,
        )
        st.text_area(
            "Peta Skenario & Batas Invalidasi (Atas / Bawah + Batal Bila)",
            key="peta_skenario",
            height=110,
        )
        st.text_area(
            "Pengingat Tempo per Trader",
            key="pengingat_tempo",
            height=110,
        )
        st.text_area(
            "Peringatan Risiko & Anomali",
            key="peringatan_risiko",
            height=110,
        )
        st.button(
            "Tandai Siap Publikasi",
            on_click=tandai_siap_publikasi,
        )
        st.download_button(
            "Simpan Draft (catatan pengingat ilmu)",
            data=buat_teks_draft(),
            file_name=f"draf-index-classic-{datetime.now():%Y%m%d-%H%M}.md",
            mime="text/markdown",
        )

    pesan = st.session_state.get("pesan_transfer")
    if pesan:
        st.success(pesan)


def tampilkan_liputan_news():
    """Tampilan awal: hanya liputan teks pemberitaan news hasil observasi host."""
    judul = st.session_state.get("judul_publish", "Observasi Intelligent Market VIRA MID")
    teks = st.session_state.get("ringkasan_sesi", "").strip()
    st.markdown(
        "<div style='background:#0f172a;color:#fff;border-radius:16px;padding:20px'>"
        "<span style='background:#dc2626;color:#fff;font-size:11px;font-weight:800;"
        "padding:4px 10px;border-radius:999px'>LIVE OBSERVASI</span>"
        f"<h3 style='margin:10px 0'>{judul}</h3>"
        f"<div style='line-height:1.7;white-space:pre-line'>"
        f"{teks if teks else 'Liputan teks pemberitaan news dari host / podcaster / Intelligent Market tampil di sini sesudah ringkasan kurasi ditransfer.'}"
        "</div></div>",
        unsafe_allow_html=True,
    )
    st.caption("Pewartaan siaran news berupa teks saja. Observasi edukasi, bukan sinyal, bukan janji profit.")


def tampilkan_kamera_live():
    """Satu tombol kamera layar live. Sekali tekan, kamera HP/laptop langsung aktif."""
    import streamlit.components.v1 as components

    components.html(
        """
        <div style="font-family:system-ui,sans-serif;text-align:center">
          <video id="layarLive" autoplay playsinline muted
                 style="width:100%;max-height:420px;background:#0f172a;border-radius:16px;display:none"></video>
          <button id="tombolKamera"
                  style="width:100%;padding:16px;border:0;border-radius:999px;background:#6d28d9;
                         color:#fff;font-size:17px;font-weight:700;cursor:pointer;margin-top:10px">
            📷 Kamera Layar Live
          </button>
          <p id="statusKamera" style="color:#64748b;font-size:13px">
            Tekan tombol, izinkan kamera browser, layar langsung live.
          </p>
        </div>
        <script>
          const video = document.getElementById('layarLive');
          const tombol = document.getElementById('tombolKamera');
          const status = document.getElementById('statusKamera');
          let stream = null;
          tombol.onclick = async () => {
            if (stream) {
              stream.getTracks().forEach(t => t.stop());
              stream = null; video.style.display = 'none';
              tombol.textContent = '📷 Kamera Layar Live';
              status.textContent = 'Kamera mati. Tekan lagi untuk live.';
              return;
            }
            try {
              stream = await navigator.mediaDevices.getUserMedia({video: true, audio: false});
              video.srcObject = stream; video.style.display = 'block';
              tombol.textContent = '⏹ Matikan Kamera Live';
              status.textContent = 'Kamera live aktif.';
            } catch (e) {
              status.textContent = 'Kamera belum diizinkan browser. Izinkan kamera untuk situs ini, lalu tekan lagi.';
            }
          };
        </script>
        """,
        height=520,
    )


# Harga yang sudah dikunci founder. VIRA mengikuti model member Sweater Batik.
MODEL_MASKOT = [
    ("🟣", "VIRA", "Intelligent Market, varian Pink / Emas / Biru / Batik", None),
    ("🟢", "SARI", "Admin & Akuntan, model pembukuan", 45000),
    ("🔵", "ARKA", "Teknologi Premium & Factory", 45000),
    ("🕊️", "Dovish", "Signature terbang, Zona Asia", 35000),
    ("🦅", "Hawkish", "Signature terbang, Zona Asia", 35000),
    ("🐂", "Bullish", "Signature menanduk, Zona Amerika", 35000),
    ("🐻", "Bearish", "Signature mencakar, Zona Amerika", 35000),
    ("🪙", "Gold Coin", "Emblem & dashboard koin emas", None),
]


def tampilkan_penjualan_maskot():
    """Kotak penjualan model member maskot, dari audience untuk audience."""
    st.divider()
    st.subheader("🎭 Kotak Penjualan Model Member Maskot")
    st.caption("Model berlangganan maskot kita, dari audience dan untuk audience. "
               "Dari sinilah penghasilan host dan founder.")

    pilihan = []
    for awal in range(0, len(MODEL_MASKOT), 4):
        kolom = st.columns(4)
        for i, col in enumerate(kolom):
            idx = awal + i
            if idx >= len(MODEL_MASKOT):
                continue
            wajah, nama, ket, harga = MODEL_MASKOT[idx]
            with col:
                st.markdown(
                    f"<div style='border:1px solid #e2e8f0;border-radius:14px;padding:14px;text-align:center'>"
                    f"<div style='font-size:34px'>{wajah}</div><b>{nama}</b><br>"
                    f"<small>{ket}</small><br>"
                    f"<b>{'Rp' + format(harga, ',').replace(',', '.') if harga else 'Harga menyusul'}</b></div>",
                    unsafe_allow_html=True,
                )
                if st.checkbox(f"Ambil {nama}", key=f"beli_{nama}"):
                    pilihan.append((nama, harga or 0))

    st.markdown("#### Input Pemesanan")
    nama_pembeli = st.text_input("Nama audience / member", key="nama_pembeli_maskot")
    kontak = st.text_input("Kontak WhatsApp / email", key="kontak_pembeli_maskot")
    total = sum(h for _, h in pilihan)
    if pilihan:
        st.write("Pilihan:", ", ".join(n for n, _ in pilihan))
        st.metric("Total Model Member", f"Rp{total:,}".replace(",", "."))
    if st.button("Catat Pesanan Model Maskot", use_container_width=True):
        if not pilihan:
            st.warning("Pilih dulu model maskotnya, baby.")
        elif not nama_pembeli.strip():
            st.warning("Isi nama audience / member dulu.")
        else:
            pesanan = {
                "waktu": f"{datetime.now():%Y-%m-%d %H:%M} WIB",
                "nama": nama_pembeli.strip(),
                "kontak": kontak.strip(),
                "model": [n for n, _ in pilihan],
                "total": total,
            }
            st.session_state.setdefault("pesanan_maskot", []).append(pesanan)
            st.success(f"Pesanan tercatat untuk {pesanan['nama']}: "
                       f"{', '.join(pesanan['model'])} = Rp{total:,}".replace(",", ".")
                       + ". Admin SARI yang menindaklanjuti pembayaran dan aktivasinya.")
    for pesanan in st.session_state.get("pesanan_maskot", []):
        st.write("🧾", pesanan["waktu"], "|", pesanan["nama"], "|",
                 ", ".join(pesanan["model"]), "|",
                 f"Rp{pesanan['total']:,}".replace(",", "."))
    st.link_button(
        "Daftar Subscribe & Aktifkan Model Member ->",
        "https://asuveleikha-ai.github.io/practicalaplication-forexmt5/market.html#subscribe",
        use_container_width=True,
    )


# ===== Pintu masuk: Intelligent Market - Publish X =====
st.set_page_config(page_title="Intelligent Market - Publish X", layout="wide")
st.title("Intelligent Market - Publish X")
st.caption(f"Zona Waktu WIB | {datetime.now():%d %B %Y - %H:%M:%S} WIB")

tampilkan_liputan_news()

kiri, kanan = st.columns(2)
kiri.subheader("Panel Kiri - Index Classic (Ruang Kerja Host)")
kanan.subheader("Panel Kanan - Kurasi & Rilis")

tampilkan_index_classic()
tampilkan_interaksi_audience_live()
tampilkan_penjualan_maskot()
