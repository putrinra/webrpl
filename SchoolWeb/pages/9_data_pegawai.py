import streamlit as st
import pandas as pd
import base64
from supabase import create_client, Client
import os
from supabase_config import supabase

if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.switch_page("app.py")

st.set_page_config(page_title="Data Pegawai", layout="wide")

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

# CSS Custom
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

    .data-table {
        width: 100%;
        background: white;
        border-radius: 12px;
        padding: 20px;
        box-shadow: 0 2px 10px rgba(0,0,0,0.08);
        overflow-x: auto;
        margin-top: 0 !important;
    }
    
    .table-header {
        display: grid;
        grid-template-columns: 0.5fr 2fr 0.8fr 1.2fr 1.5fr 2.5fr 1.5fr 1fr;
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
        grid-template-columns: 0.5fr 2fr 0.8fr 1.2fr 1.5fr 2.5fr 1.5fr 1fr;
        gap: 10px;
        padding: 12px 16px;
        border-bottom: 1px solid #e5e7eb;
        align-items: center;
    }
    
    .table-row:hover {
        background-color: #f9fafb;
    }
    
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

    @media (max-width: 1200px) {
        .table-header, .table-row {
            grid-template-columns: 0.5fr 1.8fr 0.8fr 1.2fr 1.4fr 2fr 1.4fr 1fr;
            font-size: 14px;
        }
    }
    </style>
""", unsafe_allow_html=True)

# Fungsi database untuk pegawai
def get_employees_from_db():
    try:
        response = supabase.table("pegawai").select("*").execute()
        if response.data:
            return response.data
        else:
            return []
    except Exception as e:
        st.error(f"Error mengambil data pegawai: {e}")
        return []

def delete_employee_from_db(employee_id):
    try:
        response = supabase.table("pegawai").delete().eq("id_pegawai", employee_id).execute()
        return True
    except Exception as e:
        st.error(f"Error menghapus pegawai: {e}")
        return False

def add_employee_to_db(employee_data):
    try:
        response = supabase.table("pegawai").insert(employee_data).execute()
        if response.data:
            return True, "Data pegawai berhasil ditambahkan!"
        else:
            return False, "Gagal menambahkan data pegawai."
    except Exception as e:
        return False, f"Error: {e}"

def get_employee_by_id(employee_id):
    try:
        response = supabase.table("pegawai").select("*").eq("id_pegawai", employee_id).execute()
        if response.data:
            return response.data[0]
        else:
            return None
    except Exception as e:
        st.error(f"Error mengambil data pegawai: {e}")
        return None

def update_employee_in_db(employee_id, employee_data):
    try:
        response = supabase.table("pegawai").update(employee_data).eq("id_pegawai", employee_id).execute()
        if response.data:
            return True, "Data pegawai berhasil diupdate!"
        else:
            return False, "Gagal mengupdate data pegawai."
    except Exception as e:
        return False, f"Error: {e}"

# Main App
def main():
    if "view" not in st.session_state:
        st.session_state.view = "list"
    if "edit_employee_id" not in st.session_state:
        st.session_state.edit_employee_id = None
    if "delete_employee_id" not in st.session_state:
        st.session_state.delete_employee_id = None
    if "confirm_delete" not in st.session_state:
        st.session_state.confirm_delete = None

    if st.session_state.view == "list":
        show_employee_list()
    elif st.session_state.view == "add":
        show_add_form()
    elif st.session_state.view == "edit":
        show_edit_form()

def show_employee_list():
    """Tampilkan daftar pegawai"""
    col1, col2 = st.columns([0.5, 11.5])

    with col1:
        if st.button("←", key="back_to_dashboard", help="Kembali ke Dashboard"):
            st.switch_page("pages/1_dashboard.py")

    with col2:
        st.markdown("""
        <div class="dashboard-header">
            <h1 class="dashboard-title">Data Pegawai</h1>
            <p class="dashboard-subtitle">MI Roudlotul Ihsan</p>
        </div>
        """, unsafe_allow_html=True)

    # Filter Section
    col1, col2, col3 = st.columns([4, 2, 2])
    with col1:
        st.markdown("**🔍 Cari Pegawai**")
    with col2:
        st.markdown("**Bulan**")
    with col3:
        st.markdown("**Tahun**")

    col1, col2, col3 = st.columns([4, 2, 2])
    with col1:
        search = st.text_input("search", placeholder="Nama, No. Telepon, atau Bagian", key="search_employee", label_visibility="collapsed")
    with col2:
        months = ["Januari", "Februari", "Maret", "April", "Mei", "Juni",
                  "Juli", "Agustus", "September", "Oktober", "November", "Desember"]
        selected_month = st.selectbox("month", months, key="month_select", label_visibility="collapsed")
    with col3:
        years = list(range(2010, 2031))
        selected_year = st.selectbox("year", years, index=years.index(2024), key="year_select", label_visibility="collapsed")

    # Tombol Tambah
    col1, col2 = st.columns([1, 11])
    with col1:
        if st.button("➕ Tambah Pegawai", key="add_employee_btn", help="Tambah Pegawai Baru"):
            st.session_state.view = "add"
            st.rerun()

    st.markdown('<p class="title" style="margin-top: 5px !important; margin-bottom: 10px !important;">Daftar Pegawai</p>', unsafe_allow_html=True)

    # Ambil data dari database
    employees = get_employees_from_db()

    # Filter pencarian
    if search:
        search_lower = search.lower()
        employees = [e for e in employees if 
                    search_lower in e.get('nama_pegawai', '').lower() or 
                    search_lower in e.get('no_telepon', '').lower() or
                    search_lower in e.get('bagian', '').lower()]

    # Tampilkan Tabel Pegawai
    if employees:
        st.markdown('<div class="data-table">', unsafe_allow_html=True)
        
        # Header tabel
        st.markdown("""
        <div class="table-header">
            <div>No</div>
            <div>Nama Pegawai</div>
            <div>JK</div>
            <div>Tahun Masuk</div>
            <div>No. Telepon</div>
            <div>Alamat</div>
            <div>Bagian</div>
            <div>Aksi</div>
        </div>
        """, unsafe_allow_html=True)
        
        # Data pegawai
        for idx, employee in enumerate(employees, 1):
            with st.container():
                col1, col2, col3, col4, col5, col6, col7, col8 = st.columns([0.5, 2, 0.8, 1.2, 1.5, 2.5, 1.5, 1])
                
                with col1:
                    st.write(f"{idx}")
                with col2:
                    st.write(employee.get('nama_pegawai', '-'))
                with col3:
                    st.write(employee.get('jenis_kelamin', '-'))
                with col4:
                    st.write(employee.get('tahun_masuk', '-'))
                with col5:
                    st.write(employee.get('no_telepon', '-'))
                with col6:
                    st.write(employee.get('alamat', '-'))
                with col7:
                    st.write(employee.get('bagian', '-'))
                with col8:
                    btn_col1, btn_col2 = st.columns(2)
                    with btn_col1:
                        if st.button("✏️", key=f"edit_{employee['id_pegawai']}", help="Edit", use_container_width=True):
                            st.session_state.edit_employee_id = employee['id_pegawai']
                            st.session_state.view = "edit"
                            st.rerun()
                    with btn_col2:
                        if st.button("🗑️", key=f"delete_{employee['id_pegawai']}", help="Hapus", use_container_width=True):
                            st.session_state.delete_employee_id = employee['id_pegawai']
                            st.session_state.confirm_delete = True
                            st.rerun()
        
        st.markdown('</div>', unsafe_allow_html=True)
        st.markdown("---")
        st.markdown(f"**Total Pegawai:** {len(employees)} orang")
    else:
        st.info("📋 Tidak ada data pegawai yang ditemukan.")

    # Handle delete confirmation
    if st.session_state.get('delete_employee_id') and st.session_state.get('confirm_delete'):
        employee_id = st.session_state.delete_employee_id
        employee_name = next((e.get('nama_pegawai', '') for e in employees if e['id_pegawai'] == employee_id), '')
        
        st.warning(f"Apakah Anda yakin ingin menghapus data pegawai **{employee_name}**?")
        col1, col2 = st.columns(2)
        with col1:
            if st.button("✅ Ya, Hapus", key="confirm_delete_yes", use_container_width=True):
                if delete_employee_from_db(employee_id):
                    st.success(f"✅ Data pegawai '{employee_name}' berhasil dihapus!")
                    st.session_state.delete_employee_id = None
                    st.session_state.confirm_delete = None
                    st.rerun()
        with col2:
            if st.button("❌ Batal", key="confirm_delete_no", use_container_width=True):
                st.session_state.delete_employee_id = None
                st.session_state.confirm_delete = None
                st.rerun()

def show_add_form():
    """Tampilkan form tambah pegawai"""
    col1, col2 = st.columns([0.5, 11.5])

    with col1:
        if st.button("←", key="back_to_list", help="Kembali"):
            st.session_state.view = "list"
            st.rerun()

    with col2:
        st.markdown("""
        <div class="dashboard-header">
            <h1 class="dashboard-title">Tambah Data Pegawai</h1>
            <p class="dashboard-subtitle">MI Roudlotul Ihsan</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="form-container">', unsafe_allow_html=True)
    st.markdown('<div class="form-title">Form Tambah Data Pegawai</div>', unsafe_allow_html=True)

    with st.form("tambah_pegawai_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            nama_pegawai = st.text_input("Nama Pegawai*", placeholder="Masukkan nama lengkap")
            jenis_kelamin = st.selectbox("Jenis Kelamin*", ["Laki-laki", "Perempuan"])
            tahun_masuk = st.number_input("Tahun Masuk*", min_value=2000, max_value=2030, value=2024)
        
        with col2:
            no_telepon = st.text_input("No. Telepon*", placeholder="Contoh: 081234567890")
            bagian = st.text_input("Bagian*", placeholder="Contoh: Tata Usaha, Keamanan, Kebersihan")
        
        alamat = st.text_area("Alamat*", placeholder="Masukkan alamat lengkap", height=100)
        
        st.markdown("**\\* Wajib diisi**")
        
        submitted = st.form_submit_button("💾 Simpan Data Pegawai")
        
        if submitted:
            if not nama_pegawai or not jenis_kelamin or not tahun_masuk or not no_telepon or not alamat or not bagian:
                st.error("❌ Harap lengkapi semua field yang wajib diisi!")
            else:
                employee_data = {
                    "nama_pegawai": nama_pegawai,
                    "jenis_kelamin": jenis_kelamin,
                    "tahun_masuk": tahun_masuk,
                    "no_telepon": no_telepon,
                    "alamat": alamat,
                    "bagian": bagian
                }
                
                success, message = add_employee_to_db(employee_data)
                
                if success:
                    st.success(f"✅ {message}")
                    st.balloons()
                    st.session_state.view = "list"
                    st.rerun()
                else:
                    st.error(f"❌ {message}")

    st.markdown('</div>', unsafe_allow_html=True)

    st.info("""
    **Catatan:**
    - Field dengan tanda * (bintang) wajib diisi
    - Pastikan nomor telepon valid
    - Bagian mengacu pada posisi/jabatan pegawai
    """)

def show_edit_form():
    """Tampilkan form edit pegawai"""
    if not st.session_state.edit_employee_id:
        st.error("❌ Tidak ada data pegawai yang dipilih untuk diedit.")
        if st.button("Kembali"):
            st.session_state.view = "list"
            st.rerun()
        return

    employee_data = get_employee_by_id(st.session_state.edit_employee_id)

    if not employee_data:
        st.error("❌ Data pegawai tidak ditemukan.")
        if st.button("Kembali"):
            st.session_state.view = "list"
            st.rerun()
        return

    col1, col2 = st.columns([0.5, 11.5])

    with col1:
        if st.button("←", key="back_to_list_edit", help="Kembali"):
            st.session_state.view = "list"
            st.session_state.edit_employee_id = None
            st.rerun()

    with col2:
        st.markdown("""
        <div class="dashboard-header">
            <h1 class="dashboard-title">Edit Data Pegawai</h1>
            <p class="dashboard-subtitle">MI Roudlotul Ihsan</p>
        </div>
        """, unsafe_allow_html=True)

    st.markdown('<div class="form-container">', unsafe_allow_html=True)
    st.markdown(f'<div class="form-title">Edit Data: {employee_data["nama_pegawai"]}</div>', unsafe_allow_html=True)

    with st.form("edit_pegawai_form"):
        col1, col2 = st.columns(2)
        
        with col1:
            nama_pegawai = st.text_input("Nama Pegawai*", value=employee_data.get('nama_pegawai', ''))
            jenis_kelamin = st.selectbox("Jenis Kelamin*", ["Laki-laki", "Perempuan"], 
                                        index=0 if employee_data.get('jenis_kelamin') == "Laki-laki" else 1)
            
            tahun_masuk_value = employee_data.get('tahun_masuk', 2024)
            try:
                if isinstance(tahun_masuk_value, str):
                    tahun_masuk_value = int(tahun_masuk_value)
            except (ValueError, TypeError):
                tahun_masuk_value = 2024
                
            tahun_masuk = st.number_input("Tahun Masuk*", min_value=2000, max_value=2030, value=tahun_masuk_value)
        
        with col2:
            no_telepon = st.text_input("No. Telepon*", value=employee_data.get('no_telepon', ''))
            bagian = st.text_input("Bagian*", value=employee_data.get('bagian', ''))
        
        alamat = st.text_area("Alamat*", value=employee_data.get('alamat', ''), height=100)
        
        st.markdown("**\\* Wajib diisi**")
        
        submitted = st.form_submit_button("💾 Update Data Pegawai")
        
        if submitted:
            if not nama_pegawai or not jenis_kelamin or not tahun_masuk or not no_telepon or not alamat or not bagian:
                st.error("❌ Harap lengkapi semua field yang wajib diisi!")
            else:
                update_data = {
                    "nama_pegawai": nama_pegawai,
                    "jenis_kelamin": jenis_kelamin,
                    "tahun_masuk": tahun_masuk,
                    "no_telepon": no_telepon,
                    "alamat": alamat,
                    "bagian": bagian
                }
                
                success, message = update_employee_in_db(st.session_state.edit_employee_id, update_data)
                
                if success:
                    st.success(f"✅ {message}")
                    st.session_state.edit_employee_id = None
                    st.session_state.view = "list"
                    st.rerun()
                else:
                    st.error(f"❌ {message}")

    st.markdown('</div>', unsafe_allow_html=True)

    st.info("""
    **Catatan:**
    - Field dengan tanda * (bintang) wajib diisi
    - Pastikan semua data sudah benar sebelum menyimpan
    """)

if __name__ == "__main__":
    main()