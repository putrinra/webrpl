import streamlit as st
import pandas as pd
import calendar
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.platypus import SimpleDocTemplate, Table, TableStyle, Paragraph, Spacer
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet
import io
from supabase_config import supabase

st.set_page_config(page_title="Rekap Absen - MI Roudlotul Ihsan", layout="wide")

# Validasi: Harus ada selected_siswa
if "selected_siswa" not in st.session_state or st.session_state.selected_siswa is None:
    st.error("⚠ Tidak ada siswa yang dipilih!")
    if st.button("← Kembali ke Data Siswa"):
        st.switch_page("pages/4_data_siswa_kelas_3.py")
    st.stop()

siswa = st.session_state.selected_siswa

# CSS Custom
st.markdown("""
<style>
    [data-testid="stSidebar"] {
        display: none;
    }
    .dashboard-header {
        background: linear-gradient(135deg, #4C763B 0%, #6B9654 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 20px;
    }
    .dashboard-title {
        font-size: 32px;
        font-weight: 700;
        margin: 0;
        color: white;
    }
</style>
""", unsafe_allow_html=True)

# Header dengan tombol kembali
col1, col2 = st.columns([1, 11])

with col1:
    if st.button("←", key="back_to_data_siswa", help="Kembali"):
        st.switch_page("pages/4_data_siswa_kelas_3.py")

with col2:
    st.markdown("""
    <div class="dashboard-header">
        <h1 class="dashboard-title">📄 Rekap Absensi</h1>
        <p style="margin: 10px 0 0 0; opacity: 0.95;">MI Roudlotul Ihsan</p>
    </div>
    """, unsafe_allow_html=True)

st.markdown("---")

# Info Siswa
st.markdown(f"### 👤 {siswa['nama_siswa']}")
col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"*NIS:* {siswa.get('nis', '-')}")
with col2:
    st.markdown(f"*Kelas:* {siswa.get('kelas', '-')}")
with col3:
    st.markdown(f"*No Absen:* {siswa.get('no_absen', '-')}")

st.markdown("---")

# Pilih bulan dan tahun
col1, col2 = st.columns(2)

with col1:
    bulan = st.selectbox(
        "Pilih Bulan", 
        range(1, 13), 
        format_func=lambda x: calendar.month_name[x],
        index=datetime.now().month - 1
    )

with col2:
    tahun = st.selectbox(
        "Pilih Tahun", 
        range(2020, 2031), 
        index=datetime.now().year - 2020
    )

# Ambil data presensi dari Supabase
try:
    # Hitung tanggal awal dan akhir bulan
    start_date = f"{tahun}-{bulan:02d}-01"
    end_date = f"{tahun}-{bulan:02d}-{calendar.monthrange(tahun, bulan)[1]}"
    
    # Query data presensi dari Supabase
    response = supabase.table("presensi")\
        .select("*")\
        .eq("id_siswa", siswa['id_siswa'])\
        .gte("tanggal_presensi", start_date)\
        .lte("tanggal_presensi", end_date)\
        .execute()
    
    # Mapping status angka ke teks
    status_mapping = {
        1: "Hadir",
        2: "Izin", 
        3: "Sakit",
        4: "Alpha"
    }
    
    # Buat dictionary dari data presensi untuk akses cepat
    presensi_dict = {}
    for row in response.data:
        tanggal = row['tanggal_presensi']
        status_angka = row['status']
        presensi_dict[tanggal] = status_mapping.get(status_angka, "Alpha")
    
    # Buat dataframe lengkap untuk bulan tersebut
    hari_dalam_bulan = calendar.monthrange(tahun, bulan)[1]
    absensi_data = []
    
    for i in range(hari_dalam_bulan):
        date_str = f"{tahun}-{bulan:02d}-{i+1:02d}"
        hari = calendar.day_name[datetime.strptime(date_str, "%Y-%m-%d").weekday()]
        status = presensi_dict.get(date_str, "Alpha")
        absensi_data.append({
            "Tanggal": date_str,
            "Hari": hari,
            "Status": status
        })
    
    absensi = pd.DataFrame(absensi_data)
    
except Exception as e:
    st.error(f"Error mengambil data dari database: {e}")
    # Fallback ke data kosong jika error
    hari_dalam_bulan = calendar.monthrange(tahun, bulan)[1]
    absensi = pd.DataFrame({
        "Tanggal": [f"{tahun}-{bulan:02d}-{i+1:02d}" for i in range(hari_dalam_bulan)],
        "Hari": [calendar.day_name[datetime(tahun, bulan, i+1).weekday()] for i in range(hari_dalam_bulan)],
        "Status": ["Alpha"] * hari_dalam_bulan  # Default Alpha jika tidak ada data
    })

st.markdown("### 📅 Data Absensi")
st.dataframe(
    absensi, 
    use_container_width=True,
    hide_index=True,
    column_config={
        "Tanggal": st.column_config.DateColumn("Tanggal", format="DD/MM/YYYY"),
        "Hari": st.column_config.TextColumn("Hari"),
        "Status": st.column_config.TextColumn("Status")
    }
)

# Statistik Kehadiran
st.markdown("---")
st.markdown("### 📊 Statistik Kehadiran")

col1, col2, col3, col4 = st.columns(4)

with col1:
    hadir = (absensi['Status'] == 'Hadir').sum()
    st.metric("✅ Hadir", hadir)

with col2:
    izin = (absensi['Status'] == 'Izin').sum()
    st.metric("📝 Izin", izin)

with col3:
    sakit = (absensi['Status'] == 'Sakit').sum()
    st.metric("🤒 Sakit", sakit)

with col4:
    alpha = (absensi['Status'] == 'Alpha').sum()
    st.metric("❌ Alpha", alpha)

# Persentase kehadiran
if len(absensi) > 0:
    persentase = (hadir / len(absensi)) * 100
else:
    persentase = 0
    
st.markdown(f"*Persentase Kehadiran:* {persentase:.1f}%")

# Progress bar
st.progress(persentase / 100)

st.markdown("---")

# ------------------- Fungsi untuk membuat PDF -------------------
def buat_pdf(data, siswa_info, bulan, tahun):
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4)
    styles = getSampleStyleSheet()
    elemen = []

    # Header PDF
    elemen.append(Paragraph("<b>REKAP ABSENSI SISWA</b>", styles["Title"]))
    elemen.append(Spacer(1, 12))
    
    # Info Siswa
    elemen.append(Paragraph(f"<b>Nama:</b> {siswa_info['nama_siswa']}", styles["Normal"]))
    elemen.append(Paragraph(f"<b>NIS:</b> {siswa_info.get('nis', '-')}", styles["Normal"]))
    elemen.append(Paragraph(f"<b>Kelas:</b> {siswa_info.get('kelas', '-')}", styles["Normal"]))
    elemen.append(Paragraph(f"<b>No Absen:</b> {siswa_info.get('no_absen', '-')}", styles["Normal"]))
    elemen.append(Paragraph(f"<b>Bulan:</b> {calendar.month_name[bulan]} {tahun}", styles["Normal"]))
    elemen.append(Spacer(1, 20))

    # Tabel Absensi
    table_data = [["Tanggal", "Hari", "Status"]] + data.values.tolist()
    t = Table(table_data)
    t.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#4C763B")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 1, colors.black),
        ("ALIGN", (0, 0), (-1, -1), "CENTER"),
        ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
        ("FONTSIZE", (0, 0), (-1, -1), 10),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f0f0f0")]),
    ]))
    elemen.append(t)
    
    # Statistik
    elemen.append(Spacer(1, 20))
    hadir = (data['Status'] == 'Hadir').sum()
    izin = (data['Status'] == 'Izin').sum()
    sakit = (data['Status'] == 'Sakit').sum()
    alpha = (data['Status'] == 'Alpha').sum()
    
    elemen.append(Paragraph("<b>STATISTIK KEHADIRAN</b>", styles["Heading2"]))
    elemen.append(Paragraph(f"Hadir: {hadir} hari", styles["Normal"]))
    elemen.append(Paragraph(f"Izin: {izin} hari", styles["Normal"]))
    elemen.append(Paragraph(f"Sakit: {sakit} hari", styles["Normal"]))
    elemen.append(Paragraph(f"Alpha: {alpha} hari", styles["Normal"]))
    elemen.append(Paragraph(f"<b>Persentase Kehadiran: {(hadir/len(data)*100):1f}%</b>", styles["Normal"]))
    
    doc.build(elemen)
    buffer.seek(0)
    return buffer

# ------------------- Tombol Download -------------------
col1, col2 = st.columns(2)

with col1:
    # Download CSV
    csv = absensi.to_csv(index=False).encode('utf-8')
    st.download_button(
        label="📥 Download Data (CSV)",
        data=csv,
        file_name=f"Rekap_Absen_{siswa['nama_siswa']}_{bulan}_{tahun}.csv",
        mime='text/csv',
        use_container_width=True
    )

with col2:
    # Download PD
    if st.button("📄 Download PDF", use_container_width=True):
        pdf_buffer = buat_pdf(absensi, siswa, bulan, tahun)
        st.download_button(
            label="⬇ Klik untuk mengunduh PDF",
            data=pdf_buffer,
            file_name=f"Rekap_Absen_{siswa['nama_siswa']}_{bulan}_{tahun}.pdf",
            mime="application/pdf",
            use_container_width=True
        )