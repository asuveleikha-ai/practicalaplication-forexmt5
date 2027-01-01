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
from urllib.parse import quote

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


def buat_link_index_publish():
    """Jembatan Index Classic (Streamlit) -> Index Market (GitHub Pages).

    Membawa judul dan Ringkasan Sesi lewat alamat link.
    Host tetap yang mengklik dan membagikan, tidak tayang otomatis.
    """
    judul = st.session_state.get("judul_publish", "Observasi Intelligent Market VIRA MID")
    laporan = st.session_state.get("ringkasan_sesi", "")
    dasar = "https://asuveleikha-ai.github.io/practicalaplication-forexmt5/market.html"
    return f"{dasar}?judul={quote(judul)}&laporan={quote(laporan)}"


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
        st.text_input(
            "Judul Publish untuk Laman 3",
            key="judul_publish",
            value="Observasi Intelligent Market VIRA MID",
        )
        st.button(
            "Tandai Siap Publikasi",
            on_click=tandai_siap_publikasi,
        )
        st.link_button(
            "Buka Laman 3 Index Market (bawa laporan ini) ->",
            buat_link_index_publish(),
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
