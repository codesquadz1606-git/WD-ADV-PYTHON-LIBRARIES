import streamlit as st
import pandas as pd
import numpy as np

df=pd.DataFrame({
"Month": pd.date_range("2025-01-01", periods=12, freq="MS"),
"Sales": [120, 135, 150, 140, 160, 175, 170, 185, 210, 260, 290, 230],
"Profit": [15, 18, 20, 17, 22, 25, 23, 26, 30, 38, 44, 33],
})

st.subheader("Line Chart")
st.line_chart(df,x="Month",y=["Sales","Profit"])

st.subheader("Bar Chart")
st.bar_chart(df,x="Month",y="Sales",horizontal=True,color='#1F7A6C')

st.subheader("Area Chart")
st.area_chart(df,x='Month',y=['Sales','Profit'])

st.subheader("Scatter Chart")
rng=np.random.default_rng(1)
pts=pd.DataFrame({"Price":rng.uniform(100,1000,80),'Units':rng.integers(1,50,80), 'Category':rng.choice(["A","B"],80)})

st.scatter_chart(pts,x='Price',y='Units',color='Category')

st.divider()

# plotly
import plotly.express as px

df1 = pd.DataFrame({
"Region": ["North", "South", "East", "West"] * 2,
"Year": [2024] * 4 + [2025] * 4,
"Sales": [80, 70, 55, 85, 91, 81, 61, 91],
})

fig=px.bar(df1,x='Region',y='Sales',color='Year',barmode='group',title='Region-Wise Sales',text_auto=True)
st.plotly_chart(fig)

pie=px.pie(df1[df1['Year']==2024],names='Region',values='Sales')
st.plotly_chart(pie)

event=st.plotly_chart(fig,on_select='rerun',key='sales_chart')
if event and event.selection.points:
    st.write("What you have selected:",event.selection.points)
    st.write("Region You selected:",event.selection.points[0]['label'],"at",event.selection.points[0]['marker_color'])

# Matplotlib
import matplotlib.pyplot as plt
marks=np.random.default_rng(7).normal(65,12,200)

fig,ax=plt.subplots(figsize=(7,3))
ax.hist(marks,bins=20,edgecolor='white',color='Red')
ax.set_xlabel("Marks")
ax.set_ylabel("Students")
ax.set_title("Marks Distribution")
st.pyplot(fig)
