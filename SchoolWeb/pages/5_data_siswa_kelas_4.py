import streamlit as st
import pandas as pd
from datetime import datetime, date
import calendar
import base64
from supabase import create_client, Client
import os
from supabase_config import supabase

st.set_page_config(page_title="Data Siswa Kelas 3 - MI Roudlotul Ihsan", layout="wide")

# Fungsi untuk mendapatkan data dari Supabase
def get_siswa_kelas_3():
    try:
        # Ambil guru yang mengajar kelas 3
        guru_response = supabase.table("guru").select("id_guru").eq("kelas", "3").execute()
        if not guru_response.data:
            return []

        id_guru_list = [guru['id_guru'] for guru in guru_response.data]

        # Ambil siswa yang id_guru-nya ada di id_guru_list
        siswa_response = supabase.table("siswa").select("*").in_("id_guru", id_guru_list).execute()
        return siswa_response.data

    except Exception as e:
        st.error(f"Error mengambil data siswa: {e}")
        return []

def get_guru_kelas_3():
    try:
        response = supabase.table("guru").select("*").execute()
        return response.data
    except Exception as e:
        st.error(f"Error mengambil data guru: {e}")
        return []

def create_siswa(data):
    try:
        response = supabase.table("siswa").insert(data).execute()
        return response.data[0] if response.data else None
    except Exception as e:
        st.error(f"Error membuat data siswa: {e}")
        return None

def update_siswa(id_siswa, data):
    try:
        response = supabase.table("siswa").update(data).eq("id_siswa", id_siswa).execute()
        return response.data[0] if response.data else None
    except Exception as e:
        st.error(f"Error mengupdate data siswa: {e}")
        return None

def delete_siswa(id_siswa):
    try:
        response = supabase.table("siswa").delete().eq("id_siswa", id_siswa).execute()
        return True
    except Exception as e:
        st.error(f"Error menghapus data siswa: {e}")
        return False

# Inisialisasi session state
if 'students_kelas_3' not in st.session_state:
    st.session_state.students_kelas_3 = get_siswa_kelas_3()

if 'guru_data' not in st.session_state:
    st.session_state.guru_data = get_guru_kelas_3()

if 'selected_month' not in st.session_state:
    st.session_state.selected_month = datetime.now().month

if 'selected_year' not in st.session_state:
    st.session_state.selected_year = datetime.now().year

if 'show_notes' not in st.session_state:
    st.session_state.show_notes = None

if 'edit_student' not in st.session_state:
    st.session_state.edit_student = None

if 'show_detail' not in st.session_state:
    st.session_state.show_detail = None

# CSS Custom (tetap sama seperti sebelumnya)
st.markdown("""
<style>
    [data-testid="stSidebar"] {
        display: none;
    }

    /* Tombol kecil untuk back, add, dan aksi */
    div[data-testid="stButton"] > button[title="Kembali ke Dashboard"],
    div[data-testid="stButton"] > button[title="Kembali"],
    div[data-testid="stButton"] > button[title="Tambah Siswa"],
    div[data-testid="stButton"] > button[title="Lihat Rekap"],
    div[data-testid="stButton"] > button[title="Edit Data"],
    div[data-testid="stButton"] > button[title="Hapus"] {
        padding: 6px 10px;
        font-size: 14px;
        min-width: 36px;
        height: 44px;
        display: flex;
        align-items: center;
        justify-content: center;
    }

    /* Tombol navigasi besar (global, tapi exclude tombol kecil) */
    div[data-testid="stButton"] > button:not([title="Kembali ke Dashboard"]):not([title="Kembali"]):not([title="Tambah Siswa"]):not([title="Lihat Rekap"]):not([title="Edit Data"]):not([title="Hapus"]) {
        width: 100%;
        padding: 15px 25px;
        font-size: 16px;
        font-weight: 600;
        border-radius: 12px;
        background: linear-gradient(135deg, #4C763B 0%, #6B9654 50%, #4C763B 100%);
        color: white;
        border: none;
        box-shadow: 0 4px 15px rgba(76, 118, 59, 0.3);
        transition: all 0.3s ease;
    }

    div[data-testid="stButton"] > button:not([title="Kembali ke Dashboard"]):not([title="Kembali"]):not([title="Tambah Siswa"]):not([title="Lihat Rekap"]):not([title="Edit Data"]):not([title="Hapus"]):hover {
        transform: translateY(-3px);
        box-shadow: 0 6px 20px rgba(76, 118, 59, 0.4);
        background: linear-gradient(135deg, #3a5e2f 0%, #5a8043 50%, #3a5e2f 100%);
    }

    .dashboard-header {
        background: linear-gradient(135deg, #4C763B 0%, #6B9654 100%);
        padding: 15px;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 6px;
        box-shadow: 0 4px 10px rgba(0,0,0,0.1);
    }

    .dashboard-title {
        font-size: 32px;
        font-weight: 700;
        margin: 0;
    }

    .dashboard-subtitle {
        font-size: 16px;
        margin-top: 10px;
        opacity: 0.95;
    }

    .info-container {
        background: white;
        padding: 25px;
        border-radius: 12px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.08);
        margin-bottom: 25px;
    }

    .table-container {
        overflow-x: auto;
        background: white;
        border-radius: 12px;
        padding: 20px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.08);
    }

    .action-buttons {
        display: flex;
        gap: 8px;
        justify-content: center;
        align-items: center;
    }

    .info-box {
        background: #f0f9ff;
        border-left: 4px solid #0284c7;
        padding: 15px;
        border-radius: 8px;
        margin: 15px 0;
    }
</style>
""", unsafe_allow_html=True)

# Fungsi helper
def get_month_name(month_num):
    months = ["Januari", "Februari", "Maret", "April", "Mei", "Juni",
              "Juli", "Agustus", "September", "Oktober", "November", "Desember"]
    return months[month_num - 1]

def get_days_in_month(year, month):
    return calendar.monthrange(year, month)[1]

def get_nama_guru_by_id(id_guru):
    if not id_guru:
        return "Tidak Diketahui"
    
    for guru in st.session_state.guru_data:
        if guru['id_guru'] == id_guru:
            return guru['nama_guru']
    return "Tidak Diketahui"

# Fungsi untuk refresh data
def refresh_data():
    st.session_state.students_kelas_3 = get_siswa_kelas_3()
    st.session_state.guru_data = get_guru_kelas_3()

# Fungsi halaman data siswa
def halaman_data_siswa(students):
    col1, col2 = st.columns([1, 11])
    with col1:
        if st.button("←", key="back_to_dashboard", help="Kembali ke Dashboard"):
            st.switch_page("pages/1_dashboard.py")
    
    with col2:
        st.markdown("""
        <div class="dashboard-header">
            <h1 class="dashboard-title">Data Siswa Kelas 3</h1>
            <p class="dashboard-subtitle">MI Roudlotul Ihsan</p>
        </div>
        """, unsafe_allow_html=True)
    
    # Debug: Tampilkan data guru untuk memastikan data terload
    st.write(f"Jumlah data guru: {len(st.session_state.guru_data)}")
    
    # Refresh data
    if st.button("🔄 Refresh Data", key="refresh_data"):
        refresh_data()
        st.rerun()
    
    # Search dan Filter
    col1, col2, col3 = st.columns([3, 2, 2])
    
    with col1:
        search = st.text_input("🔍 Cari siswa...", placeholder="Nama atau NIS", key="search_student")
    
    with col2:
        months = ["Januari", "Februari", "Maret", "April", "Mei", "Juni",
                  "Juli", "Agustus", "September", "Oktober", "November", "Desember"]
        selected_month = st.selectbox("Bulan", months, index=datetime.now().month - 1, key="month_select")
        st.session_state.selected_month = months.index(selected_month) + 1
    
    with col3:
        years = list(range(2020, 2031))
        selected_year = st.selectbox("Tahun", years, index=years.index(datetime.now().year), key="year_select")
        st.session_state.selected_year = selected_year
    
    # Tombol Tambah Siswa
    col1, col2, col3 = st.columns([1, 1, 10])
    with col1:
        if st.button("➕ Tambah", use_container_width=False, key="add_student", help="Tambah Siswa"):
            st.session_state.edit_student = "new"
            st.rerun()
    
    # Info Wali Kelas dan Jumlah Siswa
    st.markdown("---")
    
    # Cari guru wali kelas 3
    wali_kelas = "Tidak Diketahui"
    for guru in st.session_state.guru_data:
        if guru.get('kelas') == '3' or guru.get('kkelas') == '3':
            wali_kelas = guru['nama_guru']
            break
    
    col1, col2 = st.columns(2)
    with col1:
        st.markdown(f"*Wali Kelas:* {wali_kelas}")
    with col2:
        st.markdown(f"*Jumlah Siswa:* {len(students)} orang")
    
    # Filter students berdasarkan pencarian
    filtered_students = students
    if search:
        search_lower = search.lower()
        filtered_students = [s for s in students if 
                           search_lower in s['nama_siswa'].lower() or
                           search_lower in str(s.get('nis', '')).lower()]
    
    # Tampilan tabel
    if filtered_students:
        # Tampilkan tabel
        st.markdown('<div class="table-container">', unsafe_allow_html=True)
        
        # Header tabel
        cols = st.columns([1, 2, 1, 1, 1, 1.5, 2, 2, 2, 2, 2])
        headers = ['ID', 'Nama', 'NIS', 'No Absen', 'Jenis Kelamin', 'Tanggal Lahir', 'Nama Ayah', 'Nama Ibu', 'Alamat', 'Wali Kelas', 'Aksi']
        
        for i, header in enumerate(headers):
            cols[i].markdown(f"{header}")
        
        st.markdown("---")
        
        # Data siswa
        for student in filtered_students:
            cols = st.columns([1, 2, 1, 1, 1, 1.5, 2, 2, 2, 2, 2])
            
            cols[0].write(student['id_siswa'])
            cols[1].write(student['nama_siswa'])
            cols[2].write(student.get('nis', ''))
            cols[3].write(student.get('no_absen', ''))
            cols[4].write(student.get('gender', ''))
            
            # Tanggal lahir
            tanggal_lahir = student.get('tanggal_lahir', '')
            if tanggal_lahir:
                cols[5].write(tanggal_lahir)
            else:
                cols[5].write('-')
            
            cols[6].write(student.get('nama_ayah', '-'))
            cols[7].write(student.get('nama_ibu', '-'))
            cols[8].write(student.get('alamat', '-'))
            
            # Wali Kelas - pastikan id_guru ada
            id_guru = student.get('id_guru')
            cols[9].write(get_nama_guru_by_id(id_guru))
            
            with cols[10]:
                action_cols = st.columns(3)  # UBAH DARI 2 MENJADI 3 KOLOM
                
                with action_cols[0]:
                    if st.button("📄", key=f"rekap_{student['id_siswa']}", use_container_width=True, help="Lihat Rekap"):
                        # Simpan data siswa yang dipilih ke session state
                        st.session_state.selected_siswa = {
                            'id_siswa': student['id_siswa'],
                            'nama_siswa': student['nama_siswa'],
                            'nis': student.get('nis', ''),
                            'no_absen': student.get('no_absen', ''),
                            'kelas': '3'
                        }
                        st.switch_page("pages/rekap_absen_2.py")
                
                with action_cols[1]:
                    if st.button("✏️", key=f"edit_{student['id_siswa']}", use_container_width=True, help="Edit Data"):
                        st.session_state.edit_student = student['id_siswa']
                        st.rerun()
                
                with action_cols[2]:
                    if st.button("🗑️", key=f"delete_{student['id_siswa']}", use_container_width=True, help="Hapus"):
                        if delete_siswa(student['id_siswa']):
                            refresh_data()
                            st.success(f"Siswa {student['nama_siswa']} berhasil dihapus!")
                            st.rerun()
            
            st.markdown("---")
        
        st.markdown('</div>', unsafe_allow_html=True)
    
    else:
        st.info("Tidak ada data siswa yang ditemukan.")

# Fungsi halaman edit siswa
def halaman_edit_siswa():
    if st.session_state.edit_student == "new":
        student = None
        title = "Tambah Siswa Baru"
        default_tanggal_lahir = datetime(2015, 1, 1).date()  # Default untuk siswa kelas 3
    else:
        student = next((s for s in st.session_state.students_kelas_3 if s['id_siswa'] == st.session_state.edit_student), None)
        if not student:
            st.session_state.edit_student = None
            st.rerun()
            return
        title = f"Edit Data - {student['nama_siswa']}"
        # Handle tanggal lahir yang mungkin null
        if student.get('tanggal_lahir'):
            try:
                default_tanggal_lahir = datetime.strptime(student['tanggal_lahir'], '%Y-%m-%d').date()
            except:
                default_tanggal_lahir = datetime(2015, 1, 1).date()
        else:
            default_tanggal_lahir = datetime(2015, 1, 1).date()
    
    col1, col2 = st.columns([1, 11])
    with col1:
        if st.button("←", key="back_edit", help="Kembali"):
            st.session_state.edit_student = None
            st.rerun()
    
    with col2:
        st.markdown(f"""
        <div class="dashboard-header">
            <h1 class="dashboard-title">{title}</h1>
            <p class="dashboard-subtitle">Kelas 3 - MI Roudlotul Ihsan</p>
        </div>
        """, unsafe_allow_html=True)
    
    with st.form("edit_student_form", clear_on_submit=False):
        col1, col2 = st.columns(2)
        
        with col1:
            nama_siswa = st.text_input("Nama Lengkap*", value=student['nama_siswa'] if student else "")
            nis = st.text_input("NIS*", value=student.get('nis', '') if student else "")
            no_absen = st.text_input("No Absen*", value=str(student.get('no_absen', '')) if student else "")
            tanggal_lahir = st.date_input("Tanggal Lahir", value=default_tanggal_lahir)
            alamat = st.text_area("Alamat", value=student.get('alamat', '') if student else "")
        
        with col2:
            gender = st.selectbox("Jenis Kelamin*", ["Laki-laki", "Perempuan"], 
                                 index=0 if not student else (0 if student.get('gender') == "Laki-laki" else 1))
            
            # Dropdown untuk memilih guru/wali kelas
            guru_options = {guru['id_guru']: guru['nama_guru'] for guru in st.session_state.guru_data}
            
            # Debug: Tampilkan opsi guru yang tersedia
            st.write(f"Opsi guru yang tersedia: {list(guru_options.values())}")
            
            # Tentukan guru default
            default_guru_index = 0
            if student and student.get('id_guru'):
                current_guru_id = student.get('id_guru')
                if current_guru_id in guru_options:
                    default_guru_index = list(guru_options.keys()).index(current_guru_id)
                    st.write(f"Guru saat ini: {guru_options[current_guru_id]} (index: {default_guru_index})")
            
            selected_guru_id = st.selectbox(
                "Wali Kelas*",
                options=list(guru_options.keys()),
                format_func=lambda x: guru_options[x],
                index=default_guru_index
            )
            
            nama_ayah = st.text_input("Nama Ayah", value=student.get('nama_ayah', '') if student else "")
            nama_ibu = st.text_input("Nama Ibu", value=student.get('nama_ibu', '') if student else "")
        
        # Field tersembunyi untuk kelas
        kelas = "3"
        
        submitted = st.form_submit_button("💾 Simpan Data", use_container_width=True)
        
        if submitted:
            if not nama_siswa or not nis:
                st.error("Nama Siswa dan NIS wajib diisi!")
            else:
                # Persiapkan data untuk disimpan
                student_data = {
                    'nama_siswa': nama_siswa,
                    'nis': nis,
                    'no_absen': no_absen,
                    'tanggal_lahir': tanggal_lahir.strftime('%Y-%m-%d'),
                    'id_guru': selected_guru_id,
                    'nama_ayah': nama_ayah,
                    'nama_ibu': nama_ibu,
                    'alamat': alamat,
                    'gender': gender,
                    'kelas': kelas
                }
                
                # Hapus field yang kosong untuk menghindari error di database
                student_data = {k: v for k, v in student_data.items() if v is not None}
                
                if student:
                    # Update existing student
                    with st.spinner('Memperbarui data siswa...'):
                        updated_student = update_siswa(student['id_siswa'], student_data)
                        if updated_student:
                            st.success(f"Data siswa {nama_siswa} berhasil diperbarui!")
                            refresh_data()
                            st.session_state.edit_student = None
                            st.rerun()
                        else:
                            st.error("Gagal memperbarui data siswa. Silakan coba lagi.")
                else:
                    # Create new student
                    with st.spinner('Menambahkan siswa baru...'):
                        new_student = create_siswa(student_data)
                        if new_student:
                            st.success(f"Siswa {nama_siswa} berhasil ditambahkan!")
                            refresh_data()
                            st.session_state.edit_student = None
                            st.rerun()
                        else:
                            st.error("Gagal menambahkan siswa baru. Silakan coba lagi.")

# Main routing
if st.session_state.edit_student:
    halaman_edit_siswa()
else:
    students = st.session_state.students_kelas_4
    halaman_data_siswa(students)