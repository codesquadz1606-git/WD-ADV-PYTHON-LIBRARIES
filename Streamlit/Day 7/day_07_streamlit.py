import streamlit as st

st.title("Home")
st.write("Link to other Pages")
st.page_link("pages/Sales.py",label="Go to Sales")
st.page_link("pages/Settings.py",label="Go to Settings")