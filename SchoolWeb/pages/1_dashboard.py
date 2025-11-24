import streamlit as st
from PIL import Image
import base64

if "logged_in" not in st.session_state or not st.session_state.logged_in:
    st.switch_page("app.py")

st.set_page_config(page_title="Dashboard", layout="wide")

# === Tambah background ===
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

# === Konfigurasi tampilan ===
st.markdown("""
    <style>
    [data-testid="stSidebar"] {display: none;}
    header {visibility: hidden;}
    .block-container {
        padding-top: 2rem !important;
    }
    </style>
""", unsafe_allow_html=True)

# === CSS ===
st.markdown("""
    <style>
    .title {
        font-size: 30px;
        font-weight: medium;
        color: #2e7d32;
        margin-bottom: 15px;
    }

    .subtitle {
        font-size: 18px;
        color: #444;
        margin-bottom: 40px;
    }

    /* Force white background untuk text input (Search) */
    .stTextInput > div > div > input {
        background-color: white !important;
        color: #262730 !important;
        border: 1px solid #ffffff !important;
        border-radius: 8px !important;
        padding: 10px 15px !important;
        font-size: 15px !important;
        -webkit-text-fill-color: #262730 !important;
    }
    
    .stTextInput > div > div > input::placeholder {
        color: #9CA3AF !important;
        opacity: 0.7 !important;
    }
    
    .stTextInput > div > div > input:focus {
        border-color: #4C763B !important;
        box-shadow: 0 0 0 2px rgba(76, 118, 59, 0.2) !important;
        outline: none !important;
        background-color: white !important;
    }
    
    /* Container wrapper untuk input */
    .stTextInput > div > div {
        background-color: transparent !important;
        border: none !important;
        border-radius: 0 !important;
    }

    /* Force white background untuk selectbox (Tahun Pelajaran) */
    .stSelectbox > div > div > div {
        background-color: white !important;
        color: #262730 !important;
        border: 1px solid #ffffff !important;
        border-radius: 8px !important;
    }
    
    .stSelectbox > div > div > div:hover {
        border-color: #4C763B !important;
    }
    
    /* Dropdown menu untuk selectbox */
    [data-baseweb="popover"] {
        background-color: white !important;
    }
            
    /* Arrow/Icon dropdown untuk selectbox */
    .stSelectbox svg {
        color: #262730 !important;
        fill: #262730 !important;
    }
    
    /* Styling untuk arrow button */
    .stSelectbox button {
        background-color: white !important;
        color: #262730 !important;
    }
    
    .stSelectbox button:hover {
        background-color: #f3f4f6 !important;
    }
    
    [data-baseweb="select"] > div {
        background-color: white !important;
        color: #262730 !important;
    }
    
    /* Options dalam dropdown */
    [role="option"] {
        background-color: white !important;
        color: #262730 !important;
    }
    
    [role="option"]:hover {
        background-color: #f0f9ff !important;
    }
    
    /* Label untuk input dan select */
    .stTextInput > label,
    .stSelectbox > label {
        color: #262730 !important;
        font-weight: 500 !important;
    }

    /* Autocomplete fix */
    input:-webkit-autofill,
    input:-webkit-autofill:hover,
    input:-webkit-autofill:focus,
    input:-webkit-autofill:active {
        -webkit-box-shadow: 0 0 0 30px white inset !important;
        -webkit-text-fill-color: #262730 !important;
        box-shadow: 0 0 0 30px white inset !important;
    }

    /* Styling untuk tombol Streamlit */
    div[data-testid="stButton"] > button {
        background: linear-gradient(135deg, #4e8f6c 0%, #5b9470 50%, #487d5a 100%);
        color: white;
        border: none;
        border-radius: 10px;
        padding: 25px 0px;
        font-size: 16px;
        font-weight: 400;
        width: 100%;
        box-shadow: 0 4px 15px rgba(0,0,0,0.2);
        transition: all 0.3s ease-in-out;
    }

    div[data-testid="stButton"] > button:hover {
        transform: translateY(-3px);
        box-shadow: 0 6px 20px rgba(0,0,0,0.3);
        background: linear-gradient(135deg, #5fa37a 0%, #68b084 50%, #4a8760 100%);
    }

    div[data-testid="stButton"] > button:active {
        transform: translateY(-1px);
        box-shadow: 0 3px 10px rgba(0,0,0,0.2);
    }
    </style>
""", unsafe_allow_html=True)

# === Ambil user dari session_state ===
user = st.session_state.get("user", "Pengguna")

if 'logged_in' not in st.session_state or not st.session_state['logged_in']:
    st.warning("⚠ Silakan login terlebih dahulu.")
    st.stop()

# === Header ===
col_logo, col_text = st.columns([1, 3])
with col_logo:
    try:
        logo = Image.open("assets/logo.png")
        st.image(logo, width=100)
    except:
        st.write("")  # jika logo tidak ditemukan, skip

with col_text:
    st.markdown(
        f"<p style='color:green; font-weight:200; text-align:right;'>Selamat datang, {user}!</p>",
        unsafe_allow_html=True
    )

st.markdown('<div class="title"; font-weight:300;>Dashboard MI Roudlotul Ihsan</div>', unsafe_allow_html=True)
st.markdown('<div class="subtitle">Pilih menu di bawah ini untuk mengelola data sekolah</div>', unsafe_allow_html=True)

# === Pencarian dan Tahun Pelajaran ===
col_search, col_year = st.columns([3, 1])
with col_search:
    st.text_input("Cari", placeholder="Cari data...")

with col_year:
    tahun = st.selectbox("Tahun Pelajaran", ["2023/2024", "2024/2025", "2025/2026"])

# === Tombol Navigasi (Versi Gradasi) ===
col1, col2 = st.columns(2)

with col1:
    if st.button("Data Siswa Kelas 1", key="btn_kelas1", use_container_width=True):
        st.switch_page("pages/2_data_siswa_kelas_1.py")
    if st.button("Data Siswa Kelas 2", key="btn_kelas2", use_container_width=True):
        st.switch_page("pages/3_data_siswa_kelas_2.py")
    if st.button("Data Siswa Kelas 3", key="btn_kelas3", use_container_width=True):
        st.switch_page("pages/4_data_siswa_kelas_3.py")
    if st.button("Data Guru", key="btn_guru", use_container_width=True):
        st.switch_page("pages/8_data_guru.py")

with col2:
    if st.button("Data Siswa Kelas 4", key="btn_kelas4", use_container_width=True):
        st.switch_page("pages/5_data_siswa_kelas_4.py")
    if st.button("Data Siswa Kelas 5", key="btn_kelas5", use_container_width=True):
        st.switch_page("pages/6_data_siswa_kelas_5.py")
    if st.button("Data Siswa Kelas 6", key="btn_kelas6", use_container_width=True):
        st.switch_page("pages/7_data_siswa_kelas_6.py")