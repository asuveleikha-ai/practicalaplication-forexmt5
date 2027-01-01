"""
app.py / streamlit_app.py — Pintu masuk Streamlit VIRA MID
Index Classic-nya hidup di market.py, file ini hanya memanggilnya.
"""

from datetime import datetime

import streamlit as st

from market import tampilkan_index_classic

st.set_page_config(page_title="NIP-X Neural Index Intelligent Market", layout="wide")

st.title("NIP-X : Neural Index - Intelligent Market - Publish X")
st.caption(f"Zona Waktu WIB | {datetime.now():%d %B %Y - %H:%M:%S} WIB | Status: Neural Index Automatic Active")

kiri, kanan = st.columns(2)
kiri.subheader("Panel Kiri - Neural Index Aktif (Ruang Kerja)")
kanan.subheader("Panel Kanan - Index Publish (Ruang Kurasi & Rilis)")

tampilkan_index_classic()
