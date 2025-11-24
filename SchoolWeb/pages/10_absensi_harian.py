import streamlit as st
from supabase_config import supabase

st.title("📅 Absensi Harian")

st.write("Guru dapat memperbarui absensi siswa secara manual atau otomatis dari RFID.")

# Tampilkan daftar absensi hari ini
data = supabase.table("attendance").select("*").eq("tanggal", "2025-10-21").execute()
absensi = data.data if data.data else []

for a in absensi:
    st.write(f"{a['nama_siswa']} — {a['status']}")
