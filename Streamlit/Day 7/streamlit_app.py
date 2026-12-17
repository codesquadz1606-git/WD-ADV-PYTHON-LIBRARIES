import streamlit as st
st.set_page_config(page_title="Company App", layout="wide")

if "user" not in st.session_state:
    st.session_state.user='Guest'

home=st.Page("views/Home.py",title="Home",icon=":material/home:",default=True)
sales=st.Page("views/Sales.py",title="Sales",icon=":material/bar_chart:")
settings=st.Page("views/Settings.py",title="Settings",icon=":material/settings:")

pg=st.navigation({"Main":[home,sales],"Account":[settings]})
st.sidebar.caption(f"Logged in as : {st.session_state.user}")
pg.run()