import streamlit as st
import base64

st.set_page_config(page_title="Edit Data Guru", layout="wide")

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

# CSS sama seperti tambah_guru.py
st.markdown("""
    <style>
    [data-testid="stSidebar"] {
        display: none;
    }
    .stApp, .stApp > div, .main .block-container {
        background-color: #f5f5f5 !important;
        color: #262730 !important;
    }
    .stTextInput input {
        background-color: white !important;
        border: 2px solid #d1d5db !important;
        border-radius: 8px !important;
        height: 44px !important;
    }
    .stTextArea textarea {
        background-color: white !important;
        border: 2px solid #d1d5db !important;
        border-radius: 8px !important;
    }
    .stSelectbox [data-baseweb="select"] {
        background-color: white !important;
        border: 2px solid #d1d5db !important;
        border-radius: 8px !important;
        height: 44px !important;
    }
    div[data-testid="stButton"] > button {
        background-color: white !important;
        color: #4C763B !important;
        border: 2px solid #4C763B !important;
        border-radius: 8px !important;
        height: 44px !important;
    }
    div[data-testid="stButton"] > button:hover {
        background-color: #4C763B !important;
        color: white !important;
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
        color: white !important;
    }
    </style>
""", unsafe_allow_html=True)

# Validasi: Harus ada edit_teacher_id
if 'edit_teacher_id' not in st.session_state or st.session_state.edit_teacher_id is None:
    st.error("⚠️ Tidak ada data guru yang dipilih!")
    if st.button("← Kembali"):
        st.switch_page("pages/8_data_guru.py")
    st.stop()

# Header
col1, col2 = st.columns([0.5, 11.5])

with col1:
    if "back" in st.query_params:
        st.query_params.clear()
        st.session_state.edit_teacher_id = None
        st.switch_page("pages/8_data_guru.py")
    
    st.markdown("""
        <style>
        .back-btn-custom {
            background-color: white;
            color: #262730;
            border: 1px solid #d1d5db;
            border-radius: 8px;
            font-size: 18px;
            width: 44px;
            height: 44px;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            text-decoration: none;
        }
        </style>
        <a href="?back=true" target="_self" class="back-btn-custom">←</a>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="dashboard-header">
        <h1 class="dashboard-title">Edit Data Guru</h1>
        <p class="dashboard-subtitle">MI Roudlotul Ihsan</p>
    </div>
    """, unsafe_allow_html=True)

# Ambil data guru
teacher_to_edit = next((t for t in st.session_state.teachers if t['id_guru'] == st.session_state.edit_teacher_id), None)

if not teacher_to_edit:
    st.error("⚠️ Data tidak ditemukan!")
    if st.button("← Kembali"):
        st.session_state.edit_teacher_id = None
        st.switch_page("pages/8_data_guru.py")
    st.stop()

# Form Edit
st.markdown("### ✏️ Form Edit Data Guru")

with st.form("edit_teacher_form"):
    col1, col2 = st.columns(2)
    
    with col1:
        nama_guru = st.text_input("Nama Lengkap *", value=teacher_to_edit['nama_guru'])
        jk_value = "Laki-laki" if teacher_to_edit['jenis_kelamin'] == 'L' else "Perempuan"
        jenis_kelamin = st.selectbox("Jenis Kelamin *", ["Laki-laki", "Perempuan"], 
                                    index=0 if jk_value == "Laki-laki" else 1)
        tahun_masuk = st.number_input("Tahun Masuk *", min_value=2000, max_value=2030, 
                                     value=teacher_to_edit['tahun_masuk'], step=1)
        no_telepon = st.text_input("No. Telepon *", value=teacher_to_edit['no_telepon'])
    
    with col2:
        email = st.text_input("Email *", value=teacher_to_edit['email'])
        alamat = st.text_area("Alamat Lengkap *", value=teacher_to_edit['alamat'])
    
    st.markdown("---")
    col1, col2, col3 = st.columns([1, 1, 4])
    
    with col1:
        update_btn = st.form_submit_button("✅ Update", use_container_width=True)
    
    with col2:
        cancel_btn = st.form_submit_button("❌ Batal", use_container_width=True)
    
    if update_btn:
        if not nama_guru or not no_telepon or not email or not alamat:
            st.error("⚠️ Semua field wajib diisi!")
        elif len(no_telepon) < 10:
            st.error("⚠️ Nomor telepon tidak valid!")
        elif '@' not in email:
            st.error("⚠️ Format email tidak valid!")
        else:
            for idx, t in enumerate(st.session_state.teachers):
                if t['id_guru'] == st.session_state.edit_teacher_id:
                    st.session_state.teachers[idx] = {
                        'id_guru': st.session_state.edit_teacher_id,
                        'nama_guru': nama_guru,
                        'jenis_kelamin': 'L' if jenis_kelamin == "Laki-laki" else 'P',
                        'tahun_masuk': tahun_masuk,
                        'no_telepon': no_telepon,
                        'alamat': alamat,
                        'email': email
                    }
                    break
            
            st.success(f"✅ Data '{nama_guru}' berhasil diupdate!")
            st.session_state.edit_teacher_id = None
            
            import time
            time.sleep(2)
            st.switch_page("pages/8_data_guru.py")
    
    if cancel_btn:
        st.session_state.edit_teacher_id = None
        st.switch_page("pages/8_data_guru.py")