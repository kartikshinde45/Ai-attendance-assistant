import streamlit as st
from supabase import create_client, Client

SUPABASE_URL = st.secrets["SUPABASE_URL"]
SUPABASE_KEY = st.secrets["SUPABASE_KEY"]

if SUPABASE_KEY.startswith("sb_secret_"):
    print("SUCCESS: Supabase Secret key loaded")
elif SUPABASE_KEY.startswith("sb_publishable_"):
    print("ERROR: Publishable key is still loaded")
else:
    print("WARNING: Check the loaded Supabase key format")

supabase: Client = create_client(
    SUPABASE_URL,
    SUPABASE_KEY
)