import streamlit as st
import pandas as pd
import base64
from supabase import create_client, Client
import os
from supabase_config import supabase

if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.switch_page("app.py")

st.set_page_config(page_title="Data Guru", layout="wide")

def add_bg_from_local(image_file):
    with open(image_file, "rb") as file:
        encoded_string = base64.b64encode(file.read()).decode()
    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("data:image/png;base64,{encoded_string}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
            background-attachment: fixed;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

add_bg_from_local("assets/dashboard.png")

# CSS Custom dengan perbaikan untuk tabel
st.markdown("""
    <style>
    [data-testid="stSidebar"] {
        display: none;
    }
            
    .block-container {
        padding-top: 1rem !important;
        padding-bottom: 1rem !important;
    }
            
    .element-container {
        margin-bottom: 0.5rem !important;
    }
            
    hr {
        margin: 0.5rem 0 !important;
    }
            
    .stApp, .stApp > div, .main .block-container {
        background-color: #f5f5f5 !important;
        color: #262730 !important;
    }

    /* Dashboard header */
    .dashboard-header {
        background: linear-gradient(135deg, #4C763B 0%, #6B9654 100%);
        padding: 20px;
        border-radius: 10px;
        color: white;
        text-align: center;
        margin-bottom: 20px;
        box-shadow: 0 4px 10px rgba(0,0,0,0.15);
    }

    .dashboard-title {
        font-size: 32px;
        font-weight: 700;
        margin: 0;
        color: white !important;
    }

    .dashboard-subtitle {
        font-size: 16px;
        margin-top: 10px;
        opacity: 0.95;
        color: white !important;
    }

    .title {
        color: #262730 !important;
        font-weight: 600 !important;
        font-size: 20px !important;
        margin-top: 5px !important;
        margin-bottom: 10px !important;
    }

    /* Tabel styling */
    .data-table {
        width: 100%;
        background: white;
        border-radius: 12px;
        padding: 20px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.08);
        overflow-x: auto;
    }
    
    .table-header {
        display: grid;
        grid-template-columns: 0.5fr 2fr 0.8fr 1.2fr 1.5fr 2fr 2fr 1.2fr 1.5fr 1fr;
        gap: 10px;
        padding: 12px 16px;
        background-color: #EAF3E4;
        border-radius: 8px;
        margin-bottom: 8px;
        font-weight: 600;
        color: #2d5016;
    }
    
    .table-row {
        display: grid;
        grid-template-columns: 0.5fr 2fr 0.8fr 1.2fr 1.5fr 2fr 2fr 1.2fr 1.5fr 1fr;
        gap: 10px;
        padding: 12px 16px;
        border-bottom: 1px solid #e5e7eb;
        align-items: center;
    }
    
    .table-row:hover {
        background-color: #f9fafb;
    }
    
    .table-cell {
        padding: 4px 0;
        word-wrap: break-word;
        overflow-wrap: break-word;
    }
    
    /* Form styling */
    .form-container {
        background: white;
        padding: 30px;
        border-radius: 12px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.08);
        margin-bottom: 20px;
    }

    .form-title {
        color: #4C763B;
        font-weight: 600;
        font-size: 24px;
        margin-bottom: 20px;
        border-bottom: 2px solid #EAF3E4;
        padding-bottom: 10px;
    }

    .stButton button {
        background-color: #4C763B;
        color: white;
        border: none;
        border-radius: 8px;
        padding: 10px 20px;
        font-weight: 600;
        cursor: pointer;
        transition: all 0.3s ease;
        width: 100%;
    }

    .stButton button:hover {
        background-color: #3c5a2d;
        transform: translateY(-2px);
    }

    .back-btn {
        background-color: #6c757d !important;
        margin-right: 10px;
    }

    .back-btn:hover {
        background-color: #5a6268 !important;
    }

    /* Input styling */
    .stTextInput input {
        background-color: white !important;
        color: #262730 !important;
        border: 2px solid #d1d5db !important;
        border-radius: 8px !important;
        padding: 10px 15px !important;
        font-size: 15px !important;
        height: 44px !important;
    }
    
    .stSelectbox [data-baseweb="select"] {
        background-color: white !important;
        color: #262730 !important;
        border: 2px solid #d1d5db !important;
        border-radius: 8px !important;
        height: 44px !important;
    }
    
    .stTextArea textarea {
        background-color: white !important;
        color: #262730 !important;
        border: 2px solid #d1d5db !important;
        border-radius: 8px !important;
        padding: 10px 15px !important;
        font-size: 15px !important;
    }
    
    /* Tombol kecil untuk aksi */
    .small-btn {
        padding: 4px 8px !important;
        font-size: 12px !important;
        margin: 2px !important;
    }
    
    .edit-small-btn {
        background-color: #4C763B !important;
        color: white !important;
    }
    
    .delete-small-btn {
        background-color: #dc2626 !important;
        color: white !important;
    }

    /* Responsive design */
    @media (max-width: 1200px) {
        .table-header, .table-row {
            grid-template-columns: 0.5fr 1.5fr 0.8fr 1.2fr 1.2fr 1.5fr 1.5fr 1.2fr 1.2fr 1fr;
            font-size: 14px;
        }
    }
    
    @media (max-width: 768px) {
        .table-header, .table-row {
            grid-template-columns: 0.5fr 1fr 0.8fr 1fr 1fr 1.2fr 1.2fr 1fr 1fr 0.8fr;
            font-size: 12px;
            gap: 6px;
            padding: 8px 12px;
        }
    }
    </style>
""", unsafe_allow_html=True)

# Fungsi untuk mengambil data guru dari Supabase
def get_teachers_from_db():
    try:
        response = supabase.table("guru").select("*").execute()
        if response.data:
            return response.data
        else:
            return []
    except Exception as e:
        st.error(f"Error mengambil data guru: {e}")
        return []

# Fungsi untuk menghapus guru dari database
def delete_teacher_from_db(teacher_id):
    try:
        response = supabase.table("guru").delete().eq("id_guru", teacher_id).execute()
        return True
    except Exception as e:
        st.error(f"Error menghapus guru: {e}")
        return False

# Fungsi untuk menambahkan guru ke database
def add_teacher_to_db(teacher_data):
    try:
        response = supabase.table("guru").insert(teacher_data).execute()
        if response.data:
            return True, "Data guru berhasil ditambahkan!"
        else:
            return False, "Gagal menambahkan data guru."
    except Exception as e:
        return False, f"Error: {e}"

# Fungsi untuk mengambil data guru berdasarkan ID
def get_teacher_by_id(teacher_id):
    try:
        response = supabase.table("guru").select("*").eq("id_guru", teacher_id).execute()
        if response.data:
            return response.data[0]
        else:
            return None
    except Exception as e:
        st.error(f"Error mengambil data guru: {e}")
        return None

# Fungsi untuk update data guru
def update_teacher_in_db(teacher_id, teacher_data):
    try:
        response = supabase.table("guru").update(teacher_data).eq("id_guru", teacher_id).execute()
        if response.data:
            return True, "Data guru berhasil diupdate!"
        else:
            return False, "Gagal mengupdate data guru."
    except Exception as e:
        return False, f"Error: {e}"

# Main App
def main():
    # Session state management
    if "view" not in st.session_state:
        st.session_state.view = "list"  # 'list', 'add', 'edit'
    if "edit_teacher_id" not in st.session_state:
        st.session_state.edit_teacher_id = None
    if "delete_teacher_id" not in st.session_state:
        st.session_state.delete_teacher_id = None
    if "confirm_delete" not in st.session_state:
        st.session_state.confirm_delete = None

    # Handle view switching
    if st.session_state.view == "list":
        show_teacher_list()
    elif st.session_state.view == "add":
        show_add_form()
    elif st.session_state.view == "edit":
        show_edit_form()

def show_teacher_list():
    """Tampilkan daftar guru"""
    # Header untuk list view
    col1, col2 = st.columns([0.5, 11.5])

    with col1:
        if st.button("←", key="back_to_dashboard", help="Kembali ke Dashboard"):
            st.switch_page("pages/1_dashboard.py")

    with col2:
        st.markdown("""
        <div class="dashboard-header">
            <h1 class="dashboard-title">Data Guru</h1>
            <p class="dashboard-subtitle">MI Roudlotul Ihsan</p>
        </div>
        """, unsafe_allow_html=True)

    # Label row
    col1, col2, col3 = st.columns([4, 2, 2])
    with col1:
        st.markdown("🔍 Cari Guru**")
    with col2:
        st.markdown("*Bulan*")
    with col3:
        st.markdown("*Tahun*")

    # Input row
    col1, col2, col3 = st.columns([4, 2, 2])

    with col1:
        search = st.text_input("search", placeholder="Nama, Email, NUPTK, atau No. Telepon", key="search_teacher", label_visibility="collapsed")

    with col2:
        months = ["Januari", "Februari", "Maret", "April", "Mei", "Juni",
                  "Juli", "Agustus", "September", "Oktober", "November", "Desember"]
        selected_month = st.selectbox("month", months, key="month_select", label_visibility="collapsed")

    with col3:
        years = list(range(2010, 2031))
        selected_year = st.selectbox("year", years, index=years.index(2024), key="year_select", label_visibility="collapsed")

    st.markdown("---")

    # Title dan Tombol Tambah
    col1, col2 = st.columns([1, 11])
    with col1:
        if st.button("➕ Tambah Guru", key="add_teacher_btn", help="Tambah Guru Baru"):
            st.session_state.view = "add"
            st.rerun()

    st.markdown('<p class="title" style="margin-top: 5px !important; margin-bottom: 10px !important;">Daftar Guru</p>', unsafe_allow_html=True)

    # Ambil data dari database
    teachers = get_teachers_from_db()

    # Filter pencarian
    if search:
        search_lower = search.lower()
        teachers = [t for t in teachers if 
                    search_lower in t.get('nama_guru', '').lower() or 
                    search_lower in t.get('email', '').lower() or 
                    search_lower in t.get('no_telepon', '').lower() or
                    search_lower in t.get('nuptk', '').lower() or
                    search_lower in t.get('kelas', '').lower()]

    # Tampilkan Tabel Guru
    if teachers:
        st.markdown('<div class="data-table">', unsafe_allow_html=True)
        
        # Header tabel
        st.markdown("""
        <div class="table-header">
            <div class="table-cell">No</div>
            <div class="table-cell">Nama Guru</div>
            <div class="table-cell">JK</div>
            <div class="table-cell">Tahun Masuk</div>
            <div class="table-cell">No. Telepon</div>
            <div class="table-cell">Alamat</div>
            <div class="table-cell">Email</div>
            <div class="table-cell">NUPTK</div>
            <div class="table-cell">Kelas</div>
            <div class="table-cell">Aksi</div>
        </div>
        """, unsafe_allow_html=True)
        
        # Data guru - menggunakan Streamlit columns untuk setiap baris
        for idx, teacher in enumerate(teachers, 1):
            # Buat container untuk setiap baris
            with st.container():
                col1, col2, col3, col4, col5, col6, col7, col8, col9, col10 = st.columns([0.5, 2, 0.8, 1.2, 1.5, 2, 2, 1.2, 1.5, 1])
                
                with col1:
                    st.write(f"{idx}")
                with col2:
                    st.write(teacher.get('nama_guru', '-'))
                with col3:
                    st.write(teacher.get('jenis_kelamin', '-'))
                with col4:
                    st.write(teacher.get('tahun_masuk', '-'))
                with col5:
                    st.write(teacher.get('no_telepon', '-'))
                with col6:
                    st.write(teacher.get('alamat', '-'))
                with col7:
                    st.write(teacher.get('email', '-'))
                with col8:
                    st.write(teacher.get('nuptk', '-'))
                with col9:
                    st.write(teacher.get('kelas', '-'))
                with col10:
                    # Tombol aksi dalam satu baris
                    btn_col1, btn_col2 = st.columns(2)
                    with btn_col1:
                        if st.button("✏", key=f"edit_{teacher['id_guru']}", help="Edit data guru", 
                                   use_container_width=True):
                            st.session_state.edit_teacher_id = teacher['id_guru']
                            st.session_state.view = "edit"
                            st.rerun()
                    with btn_col2:
                        if st.button("🗑", key=f"delete_{teacher['id_guru']}", help="Hapus data guru", 
                                   use_container_width=True):
                            st.session_state.delete_teacher_id = teacher['id_guru']
                            st.session_state.confirm_delete = True
                            st.rerun()
        
        st.markdown('</div>', unsafe_allow_html=True)
        
        st.markdown("---")
        st.markdown(f"*Total Guru:* {len(teachers)} orang")
        
    else:
        st.info("📋 Tidak ada data guru yang ditemukan.")

    # Handle delete confirmation
    if st.session_state.get('delete_teacher_id') and st.session_state.get('confirm_delete'):
        teacher_id = st.session_state.delete_teacher_id
        # Cari nama guru untuk pesan konfirmasi
        teacher_name = next((t.get('nama_guru', '') for t in teachers if t['id_guru'] == teacher_id), '')
        
        # Konfirmasi hapus
        st.warning(f"Apakah Anda yakin ingin menghapus data guru *{teacher_name}*?")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("✅ Ya, Hapus", key="confirm_delete_yes", use_container_width=True):
                if delete_teacher_from_db(teacher_id):
                    st.success(f"✅ Data guru '{teacher_name}' berhasil dihapus!")
                    # Clear session state
                    st.session_state.delete_teacher_id = None
                    st.session_state.confirm_delete = None
                    st.rerun()
                else:
                    st.error("❌ Gagal menghapus data guru!")
        with col2:
            if st.button("❌ Batal", key="confirm_delete_no", use_container_width=True):
                st.session_state.delete_teacher_id = None
                st.session_state.confirm_delete = None
                st.rerun()

def show_add_form():
    """Tampilkan form tambah guru"""
    # Header khusus untuk tambah data (tanpa "Data Guru")
    col1, col2 = st.columns([0.5, 11.5])

    with col1:
        if st.button("←", key="back_to_list", help="Kembali ke Data Guru"):
            st.session_state.view = "list"
            st.rerun()

    with col2:
        st.markdown("""
        <div class="dashboard-header">
            <h1 class="dashboard-title">Tambah Data Guru</h1>
            <p class="dashboard-subtitle">MI Roudlotul Ihsan</p>
        </div>
        """, unsafe_allow_html=True)

    # Form Tambah Data Guru
    st.markdown('<div class="form-container">', unsafe_allow_html=True)
    st.markdown('<div class="form-title">Form Tambah Data Guru</div>', unsafe_allow_html=True)

    with st.form("tambah_guru_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            nama_guru = st.text_input("Nama Guru*", placeholder="Masukkan nama lengkap guru")
            jenis_kelamin = st.selectbox("Jenis Kelamin*", ["Laki-laki", "Perempuan"])
            tahun_masuk = st.number_input("Tahun Masuk*", min_value=2000, max_value=2030, value=2024)
            no_telepon = st.text_input("No. Telepon*", placeholder="Contoh: 081234567890")
        
        with col2:
            email = st.text_input("Email*", placeholder="Contoh: guru@sekolah.com")
            nuptk = st.text_input("NUPTK", placeholder="Nomor Unik Pendidik dan Tenaga Kependidikan")
            kelas = st.text_input("Kelas yang Diampu", placeholder="Contoh: 1A, 2B, 3C, dll.")
            password_guru = st.text_input("Password*", type="password", placeholder="Masukkan password")
            confirm_password = st.text_input("Konfirmasi Password*", type="password", placeholder="Ulangi password")
        
        alamat = st.text_area("Alamat*", placeholder="Masukkan alamat lengkap", height=100)
        
        st.markdown("\* Wajib diisi**")
        
        # Tombol Submit
        submitted = st.form_submit_button("💾 Simpan Data Guru")
        
        if submitted:
            # Validasi input
            if not nama_guru or not jenis_kelamin or not tahun_masuk or not no_telepon or not alamat or not email or not password_guru:
                st.error("❌ Harap lengkapi semua field yang wajib diisi!")
            elif password_guru != confirm_password:
                st.error("❌ Password dan konfirmasi password tidak cocok!")
            elif len(password_guru) < 6:
                st.error("❌ Password harus minimal 6 karakter!")
            else:
                # Siapkan data untuk disimpan
                teacher_data = {
                    "nama_guru": nama_guru,
                    "jenis_kelamin": jenis_kelamin,
                    "tahun_masuk": tahun_masuk,
                    "no_telepon": no_telepon,
                    "alamat": alamat,
                    "email": email,
                    "nuptk": nuptk if nuptk else None,
                    "kelas": kelas if kelas else None,
                    "password_guru": password_guru
                }
                
                # Simpan ke database
                success, message = add_teacher_to_db(teacher_data)
                
                if success:
                    st.success(f"✅ {message}")
                    st.balloons()
                    # Tunggu sebentar lalu kembali ke list
                    st.session_state.view = "list"
                    st.rerun()
                else:
                    st.error(f"❌ {message}")

    st.markdown('</div>', unsafe_allow_html=True)

    # Informasi tambahan
    st.info("""
    *Catatan:*
    - Field dengan tanda * (bintang) wajib diisi
    - Password harus minimal 6 karakter
    - Pastikan email yang dimasukkan valid
    - NUPTK dan Kelas bersifat opsional
    - Untuk kelas, gunakan format seperti: 1A, 2B, 3C, dll.
    """)

def show_edit_form():
    """Tampilkan form edit guru"""
    # Cek apakah ada ID guru yang akan diedit
    if not st.session_state.edit_teacher_id:
        st.error("❌ Tidak ada data guru yang dipilih untuk diedit.")
        if st.button("Kembali ke Data Guru"):
            st.session_state.view = "list"
            st.rerun()
        return

    # Ambil data guru yang akan diedit
    teacher_id = st.session_state.edit_teacher_id
    teacher_data = get_teacher_by_id(teacher_id)

    if not teacher_data:
        st.error("❌ Data guru tidak ditemukan.")
        if st.button("Kembali ke Data Guru"):
            st.session_state.view = "list"
            st.rerun()
        return

    # Header untuk edit view
    col1, col2 = st.columns([0.5, 11.5])

    with col1:
        if st.button("←", key="back_to_list_edit", help="Kembali ke Data Guru"):
            st.session_state.view = "list"
            st.session_state.edit_teacher_id = None
            st.rerun()

    with col2:
        st.markdown("""
        <div class="dashboard-header">
            <h1 class="dashboard-title">Edit Data Guru</h1>
            <p class="dashboard-subtitle">MI Roudlotul Ihsan</p>
        </div>
        """, unsafe_allow_html=True)

    # Form Edit Data Guru
    st.markdown('<div class="form-container">', unsafe_allow_html=True)
    st.markdown(f'<div class="form-title">Edit Data Guru: {teacher_data["nama_guru"]}</div>', unsafe_allow_html=True)

    with st.form("edit_guru_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            nama_guru = st.text_input("Nama Guru*", value=teacher_data.get('nama_guru', ''), placeholder="Masukkan nama lengkap guru")
            jenis_kelamin = st.selectbox("Jenis Kelamin*", ["Laki-laki", "Perempuan"], index=0 if teacher_data.get('jenis_kelamin') == "Laki-laki" else 1)
            
            # Handle tahun_masuk yang mungkin string
            tahun_masuk_value = teacher_data.get('tahun_masuk', 2024)
            try:
                if isinstance(tahun_masuk_value, str):
                    tahun_masuk_value = int(tahun_masuk_value)
            except (ValueError, TypeError):
                tahun_masuk_value = 2024
                
            tahun_masuk = st.number_input("Tahun Masuk*", min_value=2000, max_value=2030, value=tahun_masuk_value)
            no_telepon = st.text_input("No. Telepon*", value=teacher_data.get('no_telepon', ''), placeholder="Contoh: 081234567890")
        
        with col2:
            email = st.text_input("Email*", value=teacher_data.get('email', ''), placeholder="Contoh: guru@sekolah.com")
            nuptk = st.text_input("NUPTK", value=teacher_data.get('nuptk', ''), placeholder="Nomor Unik Pendidik dan Tenaga Kependidikan")
            kelas = st.text_input("Kelas yang Diampu", value=teacher_data.get('kelas', ''), placeholder="Contoh: 1A, 2B, 3C, dll.")
            password_guru = st.text_input("Password", type="password", placeholder="Kosongkan jika tidak ingin mengubah")
            confirm_password = st.text_input("Konfirmasi Password", type="password", placeholder="Kosongkan jika tidak ingin mengubah")
        
        alamat = st.text_area("Alamat*", value=teacher_data.get('alamat', ''), placeholder="Masukkan alamat lengkap", height=100)
        
        st.markdown("\* Wajib diisi**")
        
        # Tombol Submit
        submitted = st.form_submit_button("💾 Update Data Guru")
        
        if submitted:
            # Validasi input
            if not nama_guru or not jenis_kelamin or not tahun_masuk or not no_telepon or not alamat or not email:
                st.error("❌ Harap lengkapi semua field yang wajib diisi!")
            elif password_guru and password_guru != confirm_password:
                st.error("❌ Password dan konfirmasi password tidak cocok!")
            elif password_guru and len(password_guru) < 6:
                st.error("❌ Password harus minimal 6 karakter!")
            else:
                # Siapkan data untuk diupdate
                update_data = {
                    "nama_guru": nama_guru,
                    "jenis_kelamin": jenis_kelamin,
                    "tahun_masuk": tahun_masuk,
                    "no_telepon": no_telepon,
                    "alamat": alamat,
                    "email": email,
                    "nuptk": nuptk if nuptk else None,
                    "kelas": kelas if kelas else None
                }
                
                # Jika password diisi, update password juga
                if password_guru:
                    update_data["password_guru"] = password_guru
                
                # Update ke database
                success, message = update_teacher_in_db(teacher_id, update_data)
                
                if success:
                    st.success(f"✅ {message}")
                    # Clear session state dan kembali ke list
                    st.session_state.edit_teacher_id = None
                    st.session_state.view = "list"
                    st.rerun()
                else:
                    st.error(f"❌ {message}")

    st.markdown('</div>', unsafe_allow_html=True)

    # Informasi tambahan
    st.info("""
    *Catatan:*
    - Field dengan tanda * (bintang) wajib diisi
    - Kosongkan field password jika tidak ingin mengubah password
    - Password harus minimal 6 karakter jika diisi
    - Pastikan email yang dimasukkan valid
    - Untuk kelas, gunakan format seperti: 1A, 2B, 3C, dll.
    """)

# Run the app
if __name__ == "__main__":
    main()