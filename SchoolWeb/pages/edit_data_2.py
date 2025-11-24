import streamlit as st
import pandas as pd

st.set_page_config(page_title="Edit Data Siswa", layout="wide")

if "selected_siswa" not in st.session_state:
    st.warning("Tidak ada siswa yang dipilih.")
    st.stop()

siswa = st.session_state.selected_siswa
st.title(f"Edit Data Siswa - {siswa['Nama']}")

with st.form("edit_form"):
    nama = st.text_input("Nama Lengkap", siswa["Nama"])
    jk = st.selectbox("Jenis Kelamin", ["Laki-laki", "Perempuan"], index=0 if siswa["Jenis Kelamin"] == "Laki-laki" else 1)
    kelas = st.selectbox("Kelas", ["A", "B", "C"], index=["A", "B", "C"].index(siswa["Kelas"]))
    nik = st.text_input("NIK")
    nisn = st.text_input("NIS/NISN")
    alamat = st.text_area("Alamat")
    nama_ayah = st.text_input("Nama Ayah")
    nama_ibu = st.text_input("Nama Ibu")
    submit = st.form_submit_button("💾 Simpan Perubahan")

if submit:
    for i, row in st.session_state.siswa.iterrows():
        if row["ID"] == siswa["ID"]:
            st.session_state.siswa.at[i, "Nama"] = nama
            st.session_state.siswa.at[i, "Jenis Kelamin"] = jk
            st.session_state.siswa.at[i, "Kelas"] = kelas
    st.success("Data siswa berhasil diperbarui!")
    st.switch_page("pages/3_data_siswa_kelas_2.py")

if st.button("Kembali"):
    st.switch_page("pages/3_data_siswa_kelas_2.py")
