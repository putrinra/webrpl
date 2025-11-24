import streamlit as st
import base64

# Konfigurasi halaman
st.set_page_config(page_title="Tambah Data Guru", layout="wide")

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

# CSS Custom (sama seperti di data_guru.py)
st.markdown("""
    <style>
    [data-testid="stSidebar"] {
        display: none;
    }
            
    .stApp, .stApp > div, .main .block-container {
        background-color: #f5f5f5 !important;
        color: #262730 !important;
    }

    .stTextInput {
        background: transparent !important;
        border: none !important;
        padding: 0 !important;
        margin-bottom: 16px !important;
        position: relative !important;
    }
    
    .stTextInput > div,
    .stTextInput > div > div,
    .stTextInput > div > div > div {
        background: transparent !important;
        border: none !important;
        padding: 0 !important;
        margin: 0 !important;
        width: 100% !important;
    }
    
    .stTextInput > div > div > div > *:not(input) {
        display: none !important;
    }
    
    .stTextInput::before, .stTextInput::after,
    .stTextInput *::before, .stTextInput *::after {
        display: none !important;
        content: none !important;
    }
    
    .stTextInput input,
    input[type="text"],
    input[type="email"],
    input[type="tel"] {
        background-color: white !important;
        color: #262730 !important;
        border: 2px solid #d1d5db !important;
        border-radius: 8px !important;
        padding: 10px 15px !important;
        font-size: 15px !important;
        height: 44px !important;
        width: 100% !important;
        box-sizing: border-box !important;
    }
    
    .stTextInput input:focus {
        border-color: #4C763B !important;
        box-shadow: 0 0 0 3px rgba(76, 118, 59, 0.2) !important;
    }

    .stTextArea {
        background: transparent !important;
        border: none !important;
        padding: 0 !important;
        margin-bottom: 16px !important;
    }
    
    .stTextArea textarea {
        background-color: white !important;
        color: #262730 !important;
        border: 2px solid #d1d5db !important;
        border-radius: 8px !important;
        padding: 10px 15px !important;
        font-size: 15px !important;
        min-height: 100px !important;
        width: 100% !important;
    }

    .stSelectbox {
        background: transparent !important;
        border: none !important;
        padding: 0 !important;
        margin-bottom: 16px !important;
    }
    
    .stSelectbox [data-baseweb="select"] {
        background-color: white !important;
        color: #262730 !important;
        border: 2px solid #d1d5db !important;
        border-radius: 8px !important;
        height: 44px !important;
        padding: 0 10px !important;
    }

    .stNumberInput input {
        background-color: white !important;
        color: #262730 !important;
        border: 2px solid #d1d5db !important;
        border-radius: 8px !important;
        height: 44px !important;
    }

    div[data-testid="stButton"] > button {
        background-color: white !important;
        color: #4C763B !important;
        border: 2px solid #4C763B !important;
        border-radius: 8px !important;
        padding: 8px 16px !important;
        font-weight: 600 !important;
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

    [data-testid="stForm"] {
        background-color: white !important;
        padding: 25px !important;
        border-radius: 12px !important;
        border: 2px solid #e0e0e0 !important;
    }

    [data-testid="stAlert"] {
        background-color: white !important;
        border: 2px solid #d1d5db !important;
        padding: 12px 16px !important;
        border-radius: 8px !important;
    }
    
    [kind="success"] {
        background-color: #f0fdf4 !important;
        border-color: #10b981 !important;
    }
    
    [kind="error"] {
        background-color: #fef2f2 !important;
        border-color: #ef4444 !important;
    }
    </style>
""", unsafe_allow_html=True)

# Header dengan tombol kembali
col1, col2 = st.columns([0.5, 11.5])

with col1:
    if "back" in st.query_params:
        st.query_params.clear()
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
            cursor: pointer;
            text-decoration: none;
        }
        </style>
        <a href="?back=true" target="_self" class="back-btn-custom">←</a>
    """, unsafe_allow_html=True)

with col2:
    st.markdown("""
    <div class="dashboard-header">
        <h1 class="dashboard-title">Tambah Data Guru</h1>
        <p class="dashboard-subtitle">MI Roudlotul Ihsan</p>
    </div>
    """, unsafe_allow_html=True)

# Form Tambah Guru
st.markdown("### 📝 Form Tambah Guru Baru")

with st.form("add_teacher_form", clear_on_submit=True):
    col1, col2 = st.columns(2)
    
    with col1:
        nama_guru = st.text_input("Nama Lengkap *", placeholder="Contoh: Ahmad Dahlan, S.Pd.")
        jenis_kelamin = st.selectbox("Jenis Kelamin *", ["Laki-laki", "Perempuan"])
        tahun_masuk = st.number_input("Tahun Masuk *", min_value=2000, max_value=2030, value=2024, step=1)
        no_telepon = st.text_input("No. Telepon *", placeholder="Contoh: 081234567890")
    
    with col2:
        email = st.text_input("Email *", placeholder="Contoh: guru@gmail.com")
        alamat = st.text_area("Alamat Lengkap *", placeholder="Contoh: Jl. Raya Sukodono No. 123")
    
    st.markdown("---")
    col1, col2, col3 = st.columns([1, 1, 4])
    
    with col1:
        submit = st.form_submit_button("✅ Simpan", use_container_width=True)
    
    with col2:
        cancel = st.form_submit_button("❌ Batal", use_container_width=True)
    
    if submit:
        if not nama_guru or not jenis_kelamin or not no_telepon or not email or not alamat:
            st.error("⚠️ Semua field wajib diisi!")
        elif len(no_telepon) < 10:
            st.error("⚠️ Nomor telepon tidak valid!")
        elif '@' not in email or '.' not in email:
            st.error("⚠️ Format email tidak valid!")
        else:
            new_id = max([t['id_guru'] for t in st.session_state.teachers]) + 1 if st.session_state.teachers else 1
            
            new_teacher = {
                'id_guru': new_id,
                'nama_guru': nama_guru,
                'jenis_kelamin': 'L' if jenis_kelamin == "Laki-laki" else 'P',
                'tahun_masuk': tahun_masuk,
                'no_telepon': no_telepon,
                'alamat': alamat,
                'email': email
            }
            
            st.session_state.teachers.append(new_teacher)
            st.success(f"✅ Data guru '{nama_guru}' berhasil ditambahkan!")
            
            import time
            time.sleep(2)
            st.switch_page("pages/8_data_guru.py")
    
    if cancel:
        st.switch_page("pages/8_data_guru.py")