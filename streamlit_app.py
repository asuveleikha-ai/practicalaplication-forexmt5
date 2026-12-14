import streamlit as st
from datetime import datetime
import pytz

st.set_page_config(page_title="NIP-X | Neural Index - Intelligent Market - Publish X", layout="wide")

# HEADER ATAS, TIPIS DAN TERPADU
st.title("NIP-X : Neural Index - Intelligent Market - Publish X")
wib = pytz.timezone("Asia/Jakarta")
now = datetime.now(wib).strftime("%d %B %Y | %H:%M:%S WIB")
st.caption(f"Zona Sesi Aktif | {now} | Status: Neural Index Automatic Active | aichaliveret by 【entity-meta.ai¦canonical_name=meta.ai】")

if "publish_draft" not in st.session_state:
    st.session_state.publish_draft = ""
if "status" not in st.session_state:
    st.session_state.status = "Draf"

# 2 HALAMAN DALAM 1 LAYAR
kiri, kanan = st.columns([55, 45])

with kiri:
    st.subheader("Panel Kiri - Neural Index Aktif (Ruang Kerja)")
    st.info("Ruang ini untuk observasi dan validasi. Tidak langsung tayang ke publik.")
    fundamental = st.text_area("1. Fundamental & Kalender (Previous, Forecast, Actual)", height=120, placeholder="Contoh: USD 19:30 WIB, Previous 215K, Forecast 220K, Actual ...")
    teknikal = st.text_area("2. Grafik & Indikator MT5 (PIP untuk currency, Point untuk komoditas)", height=120, placeholder="Contoh: XAU/USD, Stochastic, Spread, Level observasi ...")
    anomali = st.text_area("3. Log Sesi & Anomali (GAP / di atas 30% = Peringatan)", height=100, placeholder="Contoh: Tidak ada GAP ekstrem, spread sempat melebar saat rilis ...")
    ringkasan_pilih = st.text_area("4. Ringkasan Yang Dipilih Untuk Di Transfer (Kurasi)", height=120, placeholder="Tulis hanya yang layak tayang, 5-10 menit, plus batas invalidasi ...")

    if st.button("Transfer Terkurasi ke Index Publish ->"):
        st.session_state.publish_draft = ringkasan_pilih
        st.session_state.status = "Draf"
        st.success("Terkirim ke Panel Kanan sebagai Draf. Cek dulu sebelum tayang.")

with kanan:
    st.subheader("Panel Kanan - Index Publish (Ruang Kurasi & Rilis)")
    st.warning(f"Status: {st.session_state.status} | Cek dulu, jangan tayang kalau masih Draf.")
    st.text_area("Ringkasan Sesi & Topik Utama (5-10 menit)", value=st.session_state.publish_draft, height=120)
    st.text_area("Peta Skenario & Batas Invalidasi (Atas / Bawah + Batal Bila)", height=120, placeholder="Skenario Atas: ... Batal bila ... Skenario Bawah: ... Batal bila ...")
    st.text_area("Pengingat Tempo per Trader", height=100, placeholder="Scalper menit ... Short Trader jam ... Middle Trader hari / penutupan harian ...")
    st.text_area("Peringatan Risiko & Anomali", height=80, placeholder="GAP / di atas 30% = Peringatan & Observasi, bukan ajakan entry ...")

    if st.button("Tandai Siap Publikasi"):
        st.session_state.status = "Siap Publikasi"
        st.success("Siap Publikasi. Sekarang boleh dibacakan di Ruang 2 Intelligent Market.")

st.divider()
st.caption("Aturan: Laporan ini hasil observasi dan pemetaan skenario untuk edukasi dan manajemen tempo / risiko. Bukan rekomendasi transaksi pasti atau jaminan hasil. Tidak ada kunci akses, kredensial, atau catatan pribadi di area publik.")
