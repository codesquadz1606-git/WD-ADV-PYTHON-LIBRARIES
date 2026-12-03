import streamlit as st

# st.title("Hello Streamlit")
# st.write("This is my first web app")

# name=st.text_input("Enter your name")

# if name:
#     st.write("Hello",name)

# Text Elements
st.title("Title : For a Page Big header")
st.header("Header: Section Heading")
st.subheader("SubHeader : Small Headings")

st.markdown("""
    **Bold** , *Italic* *https://streamlit.io*
    :yellow[Ayush]
    :blue-background[This is my text]

    - This is One
    1. Numbered List
""")
st.caption("Caption : This is my new Web App from Streamlit")
st.code("df=pd.read.csv('data.csv')\nprint(df.head())",language='python')
st.latex(r"EMI=\frac{P \cdot r\cdot (l+r)^n}{(1+r)^n-1}")
st.divider()

# Data Display
import pandas as pd
df=pd.DataFrame({
    "Student":["Aman","Priya","Rahul","Neha"],
    "Maths":[85,89,69,50],
    "Science":[98,76,45,79]
})

st.subheader("Interactive Dataframe")
st.dataframe(df,hide_index=True)

st.subheader("Static , Simple table")
st.table(df.set_index("Student"))

st.subheader("KPI card")
col1,col2,col3=st.columns(3)

col1.metric("Class Average",f"{df['Maths'].mean()}",delta="+3.2")
col2.metric("Top Score",f"{df["Maths"].max()}",delta=2,delta_color='normal')
col3.metric("Fail Count",1,delta="-1",delta_color='inverse')

st.divider()

# Status & Media
st.success("Data Saved")
st.info("This is informatuon")
st.warning("This is warning")
st.error("This is error")

# 1/0
try:
    1/0
except ZeroDivisionError as e:
    st.exception(e)

if st.button("Raise Toast"):
    st.toast("This is the corner popup")

st.image("https://fastly.picsum.photos/id/610/700/250.jpg?hmac=w1vqQS-eLi7_oXWqhnsXLoALGVK_8OvEvruDjjWwvms",caption="This is Sea")

