from pathlib import Path
import streamlit as st

st.set_page_config(page_title="Vighnesh Firke | AI/ML Engineer", layout="wide")
st.html('''<style>
[data-testid="stAppViewContainer"], .stApp {background:#090d10}
[data-testid="stMainBlockContainer"] {padding:0!important;max-width:none!important}
header[data-testid="stHeader"] {display:none}
iframe {display:block;border:0;width:100%!important;height:100vh!important;height:100dvh!important}
</style>''')
st.iframe(Path(__file__).with_name("index.html"), height=850)
