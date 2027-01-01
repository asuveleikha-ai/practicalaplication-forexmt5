"""
app.py / streamlit_app.py — Pintu masuk Streamlit VIRA MID
Index Classic dan interaksi audience live hidup di market.py.
"""

from datetime import datetime

import streamlit as st

from market import tampilkan_index_classic, tampilkan_interaksi_audience_live

st.set_page_config(page_title="Intelligent Market - Publish X", layout="wide")

st.title("Intelligent Market - Publish X")
st.caption(f"Zona Waktu WIB | {datetime.now():%d %B %Y - %H:%M:%S} WIB")

kiri, kanan = st.columns(2)
kiri.subheader("Panel Kiri - Index Classic (Ruang Kerja Host)")
kanan.subheader("Panel Kanan - Kurasi & Rilis")

tampilkan_index_classic()
tampilkan_interaksi_audience_live()
