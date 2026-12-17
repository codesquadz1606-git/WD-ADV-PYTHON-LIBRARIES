import streamlit as st
st.title("Settings")

name=st.text_input("Display Name ",value=st.session_state.user)
if st.button("Save"):
    st.session_state.user=name
    st.success("Saved")