"""
market.py — Index Classic VIRA MID (Laman 2, Ruangan Host)
Papan tulis observasi host + layar interaksi audience live.
Kirim hasilnya ke Laman 3 Index Market / Publish.
"""

from datetime import datetime
from urllib.parse import quote

import streamlit as st


def transfer_terkurasi_ke_index_publish():
    """Tombol: Transfer Terkurasi ke Index Publish ->"""
    ringkasan = st.session_state.get("ringkasan_kurasi", "").strip()
    if ringkasan:
        st.session_state["ringkasan_sesi"] = ringkasan
    st.session_state["pesan_transfer"] = (
        "Terkirim ke Panel Kanan sebagai Draf. Cek dulu sebelum tayang."
    )


def buat_link_index_publish():
    """Jembatan Index Classic (Streamlit) -> Laman 3 Index Market (GitHub Pages)."""
    judul = st.session_state.get("judul_publish", "Observasi Intelligent Market VIRA MID")
    laporan = st.session_state.get("ringkasan_sesi", "")
    dasar = "https://asuveleikha-ai.github.io/practicalaplication-forexmt5/market.html"
    return f"{dasar}?judul={quote(judul)}&laporan={quote(laporan)}"


def buat_teks_draft():
    s = st.session_state
    return "\n".join([
        "# Draf Index Classic VIRA MID",
        f"Waktu: {datetime.now():%Y-%m-%d %H:%M} WIB",
        "", "## 1. Fundamental & Kalender", s.get("fundamental_kalender", ""),
        "", "## 2. Grafik & Indikator MT5", s.get("grafik_mt5", ""),
        "", "## 3. Log Sesi & Anomali", s.get("log_anomali", ""),
        "", "## 4. Ringkasan Yang Dipilih Untuk Di Transfer (Kurasi)", s.get("ringkasan_kurasi", ""),
        "", "## Ringkasan Sesi & Topik Utama", s.get("ringkasan_sesi", ""),
        "", "## Peta Skenario & Batas Invalidasi", s.get("peta_skenario", ""),
        "", "## Pengingat Tempo per Trader", s.get("pengingat_tempo", ""),
        "", "## Peringatan Risiko & Anomali", s.get("peringatan_risiko", ""),
        "", "Observasi edukasi, bukan sinyal, bukan janji profit.",
    ])


def tampilkan_index_classic():
    kiri_info, kanan_info = st.columns(2)
    kiri_info.info("Ruang ini untuk observasi dan validasi. Tidak langsung tayang ke publik.")
    kanan_info.warning("Status: Draf | Cek dulu, jangan tayang kalau masih Draf.")

    kiri, kanan = st.columns(2)
    with kiri:
        st.text_area("1. Fundamental & Kalender (Previous, Forecast, Actual)",
                     key="fundamental_kalender", height=110)
        st.text_area("2. Grafik & Indikator MT5 (PIP untuk currency, Point untuk komoditas)",
                     key="grafik_mt5", height=110)
        st.text_area("3. Log Sesi & Anomali (GAP / di atas 30% = Peringatan)",
                     key="log_anomali", height=110)
        st.text_area("4. Ringkasan Yang Dipilih Untuk Di Transfer (Kurasi)",
                     key="ringkasan_kurasi", height=110)
        st.button("Transfer Terkurasi ke Index Publish ->",
                  on_click=transfer_terkurasi_ke_index_publish, use_container_width=True)
    with kanan:
        st.text_area("Ringkasan Sesi & Topik Utama (5-10 menit)",
                     key="ringkasan_sesi", height=110)
        st.text_area("Peta Skenario & Batas Invalidasi (Atas / Bawah + Batal Bila)",
                     key="peta_skenario", height=110)
        st.text_area("Pengingat Tempo per Trader", key="pengingat_tempo", height=110)
        st.text_area("Peringatan Risiko & Anomali", key="peringatan_risiko", height=110)
        st.text_input("Judul Publish untuk Laman 3", key="judul_publish",
                      value="Observasi Intelligent Market VIRA MID")
        st.download_button(
            "Simpan Draft (catatan pengingat ilmu)",
            data=buat_teks_draft(),
            file_name=f"draf-index-classic-{datetime.now():%Y%m%d-%H%M}.md",
            mime="text/markdown", use_container_width=True,
        )

    pesan = st.session_state.get("pesan_transfer")
    if pesan:
        st.success(pesan)

    # Tombol besar selalu tampil di bawah papan tulis
    st.link_button(
        "Kirim ke Laman 3 Index Market / Publish (bawa laporan ini) ->",
        buat_link_index_publish(),
        use_container_width=True,
    )
    st.caption("Klik tombol di atas untuk masuk Laman 3. Keputusan publish ada di Panel Host Laman 3.")


def tampilkan_interaksi_audience_live():
    """Layar interaksi audience live, sama seperti Ruang Audience di Laman 3."""
    st.divider()
    st.subheader("Layar Interaksi Audience Live")
    st.caption("Audience bebas berinteraksi. Host yang memilih siapa yang naik layar.")

    mode = st.radio("Susunan layar", ["1 Layar", "6 Layar", "12+ Layar", "Live One on One"],
                    horizontal=True)
    jumlah = {"1 Layar": 1, "6 Layar": 6, "12+ Layar": 12, "Live One on One": 1}[mode]
    nama = ["Host JC", "VIRA", "SARI", "ARKA", "Dovish", "Hawkish",
            "Bullish", "Bearish", "Audience 9", "Audience 10", "Audience 11", "Audience 12"]
    per_baris = 1 if jumlah == 1 else (3 if jumlah == 6 else 4)
    for awal in range(0, jumlah, per_baris):
        kolom = st.columns(per_baris)
        for i, col in enumerate(kolom):
            idx = awal + i
            if idx < jumlah:
                label = "Host Intelligent Market" if idx == 0 else "Menunggu dipanggil host"
                col.markdown(
                    f"<div style='background:#0f172a;color:#fff;border-radius:14px;"
                    f"padding:28px 8px;text-align:center'>"
                    f"<div style='font-size:28px'>{'🎙️' if idx == 0 else '👤'}</div>"
                    f"<b>{nama[idx]}</b><br><small>{label}</small></div>",
                    unsafe_allow_html=True,
                )
        st.write("")

    kiri, kanan = st.columns(2)
    with kiri:
        st.camera_input("Kamera Host (momen live)")
        if st.button("✋ Minta Dipanggil Live", use_container_width=True):
            st.session_state.setdefault("antre_live", []).append(
                f"Audience antre {datetime.now():%H:%M:%S} WIB")
        for antre in st.session_state.get("antre_live", []):
            st.write("✋", antre)
    with kanan:
        nama_audience = st.text_input("Nama kamu", key="nama_audience")
        komentar = st.text_input("Komentar / pertanyaan untuk host", key="komentar_audience")
        if st.button("Kirim Komentar", use_container_width=True) and komentar.strip():
            st.session_state.setdefault("chat_live", []).append(
                f"{nama_audience or 'Audience'}: {komentar.strip()}")
        r1, r2, r3, r4 = st.columns(4)
        for col, reaksi in [(r1, "👏"), (r2, "🔥"), (r3, "🕊️ Dovish"), (r4, "🦅 Hawkish")]:
            if col.button(reaksi, use_container_width=True):
                st.session_state.setdefault("chat_live", []).append(
                    f"{nama_audience or 'Audience'}: {reaksi}")
        for pesan in st.session_state.get("chat_live", [])[-8:]:
            st.write(pesan)

    st.subheader("🪙 Sawer Gold Coin untuk Host")
    s1, s2, s3, s4 = st.columns(4)
    for col, n in [(s1, 10), (s2, 50), (s3, 100)]:
        if col.button(f"Sawer {n} Koin", use_container_width=True):
            st.session_state["total_sawer"] = st.session_state.get("total_sawer", 0) + n
    s4.metric("Total Sawer Sesi Ini", f"{st.session_state.get('total_sawer', 0)} koin")
    st.caption("Reward audience untuk host dan founder, dicatat SARI sebagai admin dan akuntan.")
