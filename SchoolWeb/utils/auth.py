import streamlit as st
from supabase_config import supabase

def login_user(email, password):
    response = supabase.table("users").select("*").eq("email", email).eq("password", password).execute()
    if response.data:
        return response.data[0]
    return None

def require_login():
    """Cegah akses ke halaman jika belum login"""
    if "user" not in st.session_state:
        st.warning("Silakan login terlebih dahulu untuk mengakses halaman ini.")
        st.stop()

def logout_user():
    if "user" in st.session_state:
        del st.session_state["user"]
