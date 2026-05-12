import streamlit as st
from datetime import datetime

st.set_page_config(page_title="Mijn Trading Dashboard", layout="wide")
st.title("🚀 Mijn Trading Dashboard")

st.write("Welkom! Dit is je eerste versie.")

st.success("✅ Dashboard werkt! We bouwen het stap voor stap verder.")

st.info("Volgende stap: we voegen je MT4/MT5 accounts toe.")

# Tijd
st.caption(f"Laatste update: {datetime.now().strftime('%H:%M:%S')}")

# Voorbeeld tabs (later vullen we ze)
tab1, tab2, tab3 = st.tabs(["Accounts", "Grafieken", "Signals"])

with tab1:
    st.write("Hier komen straks je BlackBull en Blueberry accounts")

with tab2:
    st.write("Hier komen de equity curves")

with tab3:
    st.write("Hier komen TradingView signalen")
