"""
app.py / streamlit_app.py — Pintu masuk Streamlit VIRA MID
"""

from datetime import datetime

import streamlit as st

from market import (
    tampilkan_index_classic,
    tampilkan_interaksi_audience_live,
    tampilkan_liputan_news,
    tampilkan_penjualan_maskot,
)

st.set_page_config(page_title="Intelligent Market - Publish X", layout="wide")

st.title("Intelligent Market - Publish X")
st.caption(f"Zona Waktu WIB | {datetime.now():%d %B %Y - %H:%M:%S} WIB")

# Tampilan awal: hanya liputan teks pemberitaan news
tampilkan_liputan_news()

kiri, kanan = st.columns(2)
kiri.subheader("Panel Kiri - Index Classic (Ruang Kerja Host)")
kanan.subheader("Panel Kanan - Kurasi & Rilis")

tampilkan_index_classic()
tampilkan_interaksi_audience_live()
tampilkan_penjualan_maskot()
