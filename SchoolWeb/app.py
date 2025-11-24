import streamlit as st
import base64
from supabase_config import supabase

def img_to_base64(image_path):
    with open(image_path, "rb") as img_file:
        return base64.b64encode(img_file.read()).decode()

image_base64 = img_to_base64("assets/logo.png")

st.markdown(
    f"""
    <style>
    [data-testid="stSidebar"] {{
        display: none;
    }}

    .center-logo {{
        display: flex;
        justify-content: center;
        align-items: center;
        margin-top: 30px;
        margin-bottom: 10px;
    }}
    .center-logo img {{
        width: 330px;
        display: block;
        margin-left: auto;
        margin-right: auto;
    }}
    </style>

    <div class="center-logo">
        <img src="data:image/png;base64,{image_base64}" alt="Logo">
    </div>
    """,
    unsafe_allow_html=True
)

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

    
def login_page():
    add_bg_from_local("assets/background.png")

    st.markdown(
        """
        <h4 style="text-align:center; color:green; margin-top:10px;">
            Selamat Datang di Aplikasi MI Roudlotul Ihsan
        </h4>
        """,
        unsafe_allow_html=True
    )

    st.markdown("""
    <style>
    /* Force white background untuk semua elemen input */
    .stTextInput > div > div > input {
        width: 100% !important;
        height: 45px !important;
        border-radius: 10px !important;
        border: 1px solid #ffffff !important;
        background-color: white !important;
        color: #262730 !important;
        box-shadow: 2px 2px 6px #c9c9c9 !important;
        margin-bottom: 15px !important;
        text-align: center !important;
        font-size: 16px !important;
        padding: 0 15px !important;
    }
    
    /* Container input wrapper - fix background hitam */
    .stTextInput > div > div {
        background-color: white !important;
        border: none !important;                    /* Tidak ada border wrapper */
        border-radius: 0 !important;
    }
    
    /* Tombol show/hide password - ubah background menjadi putih */
    .stTextInput > div > div > button {
        background-color: white !important;
        color: #262730 !important;
        border: none !important;
        border-radius: 0 10px 10px 0 !important;
    }
    
    .stTextInput > div > div > button:hover {
        background-color: #f3f4f6 !important;
        color: #262730 !important;
    }
    
    /* Icon mata di tombol password */
    .stTextInput > div > div > button svg {
        color: #262730 !important;
        fill: #262730 !important;
    }
    
    /* Placeholder styling */
    .stTextInput > div > div > input::placeholder {
        color: #9CA3AF !important;
        opacity: 0.7 !important;
    }
    
    /* Focus state */
    .stTextInput > div > div > input:focus {
        border-color: #4C763B !important;
        box-shadow: 0 0 0 2px rgba(76, 118, 59, 0.2) !important;
        outline: none !important;
        background-color: white !important;
    }
    
    /* Hide label */
    .stTextInput > label {
        display: none !important;
    }
    
    /* Container untuk input */
    .stTextInput {
        margin-bottom: 15px !important;
    }
    
    /* Button styling - force white text on green background */
    .stButton > button {
        width: 100% !important;
        height: 45px !important;
        border-radius: 10px !important;
        background-color: #4C763B !important;
        color: white !important;
        font-weight: 600 !important;
        border: #4C763B !important;
        box-shadow: 2px 2px 6px #a5b9a5 !important;
        cursor: pointer !important;
        transition: all 0.3s ease !important;
    }
    
    .stButton > button:hover {
        background-color: #3a5e2f !important;
        transform: scale(1.03) !important;
        color: white !important;
    }
    
    .stButton > button:active {
        background-color: #2d4a24 !important;
        color: white !important;
    }
    
    /* Override dark mode styles */
    [data-testid="stAppViewContainer"] {
        background-color: transparent !important;
    }
                
    /* Styling untuk pesan error - TAMBAHKAN INI */
    div[data-testid="stAlert"] {
        background-color: #fee2e2 !important;
        border-left: 4px solid #dc2626 !important;
        border-radius: 8px !important;
        padding: 12px 16px !important;
    }
    
    div[data-testid="stAlert"] [data-testid="stMarkdownContainer"] p {
        color: #dc2626 !important;
        font-weight: 600 !important;
        font-size: 15px !important;
        margin: 0 !important;
    }
                
    /* Icon error */
    div[data-testid="stAlert"] svg {
        color: #dc2626 !important;
        fill: #dc2626 !important;
    }
    
    /* Styling untuk pesan success */
    div[data-testid="stAlert"][data-baseweb="notification"][kind="success"] {
        background-color: #d1fae5 !important;
        border-left: 4px solid #10b981 !important;
    }
    
    div[data-testid="stAlert"][data-baseweb="notification"][kind="success"] p {
        color: #047857 !important;
    }
                
    /* Force light theme untuk form elements */
    input[type="text"],
    input[type="password"] {
        background-color: white !important;
        color: #262730 !important;
        -webkit-text-fill-color: #262730 !important;
    }
    
    /* Autocomplete background fix */
    input:-webkit-autofill,
    input:-webkit-autofill:hover,
    input:-webkit-autofill:focus,
    input:-webkit-autofill:active {
        -webkit-box-shadow: 0 0 0 30px white inset !important;
        -webkit-text-fill-color: #262730 !important;
        box-shadow: 0 0 0 30px white inset !important;
    }
    
    /* Fix untuk div wrapper yang mungkin hitam */
    [data-baseweb="input"] {
        background-color: white !important;
    }
    
    [data-baseweb="base-input"] {
        background-color: white !important;
    }
    </style>
""", unsafe_allow_html=True)
    
    user = st.text_input("User", key="user_input", label_visibility="collapsed", placeholder="User")
    password = st.text_input("Password", type="password", key="pass_input", label_visibility="collapsed", placeholder="Password")

    login = st.button("Login", key="login_btn")
    if login:
        try:
            data = supabase.table("Admin").select("*").eq("nama_admin", user).execute()
        except Exception as e:
            st.error("Gagal terhubung ke Supabase.")
            st.write(e)
            return

        if getattr(data, "data", None):
            user_data = data.data[0]
            if user_data.get("password_admin") == password:  # jika kamu belum hash password
                st.session_state['logged_in'] = True
                st.session_state['user'] = user_data.get("username")
                st.success("Login berhasil!")
                st.switch_page("pages/1_dashboard.py")
            else:
                st.error("Password salah!")
        else:
            st.error("Username tidak ditemukan!")

    st.markdown('</div>', unsafe_allow_html=True)


if 'logged_in' not in st.session_state:
    st.session_state['logged_in'] = False

if not st.session_state.logged_in:
    login_page()
else:
    st.switch_page("pages/1_dashboard.py")