import streamlit as st

# Buttons , Checkbox & toggle
if st.button("Say Hello"):
    st.write("Hello")

if st.button("How are you?"):
    st.write("I am Fine")

st.button("Save",type="tertiary")

show=st.checkbox("Show Date")
if show:
    st.write([1,2,3])

dark=st.toggle("Dark Mode")
st.write("Toggle Value",dark)

st.divider()

# Options
city = st.radio("City",["Delhi","Mumbai","pune"],horizontal=True)
course = st.selectbox("Course",["Mern","DA","DS","Java","CCNA"])
skills = st.multiselect("Skills",["Python","SQL","Excel","PowerBi"],default="Python")

age = st.slider("Age",min_value=10,max_value=60,value=25)
salary=st.slider("Salary (LPA)",0.0,50.0,(5.0,10.0),step=1.5)
level=st.select_slider("Level",options=["Beginner","Intermediate","Advanced"])

mode=st.segmented_control("Mode",["Online","Offline","Hybrid"],default="Online")
tags=st.pills("Tags",["Remote","Startup","MNC"],selection_mode="multi")

st.write({"City":city,"Course":course,"Skills":skills,"Age":age,"Salary":salary,"Level":level,"Mode":mode,"Tags":tags})
st.divider()

# Text , number , date , time , colour inputs
import datetime as dt

name=st.text_input("Name",placeholder="Enter your name")
password=st.text_input("Password",type="password")
bio=st.text_area("About You",height=100,max_chars=200)

qty=st.number_input("Quantity",min_value=10,max_value=50,step=10)
price=st.number_input("Price",min_value=0.0,max_value=50000.0,step=1000.0,format="%.1f")

dob=st.date_input("Date of Birth",value=dt.date(2000,1,1),min_value=dt.date(1960,1,1),max_value=dt.date.today())

alarm=st.time_input("Alarm",dt.time(7,30))
color=st.color_picker("Theme Color",'#BB0C0C')
st.divider()

# Upload & Download any file
import pandas as pd
import openpyxl
file=st.file_uploader("Upload any CSV or Excel File",type=["csv","xlsx"])

if file is None:
    st.info("Upload your file first")
    st.stop()

df=pd.read_excel(file)
st.write(f"{file.name}:{df.shape[0]} rows , {df.shape[1]} columns")
st.dataframe(df.head(20),hide_index=True)

st.download_button("Download as CSV",
                   data=df.to_csv(index=False).encode("utf-8"),
                   file_name="cleaned.csv",
                   mime='text/csv'
                   )