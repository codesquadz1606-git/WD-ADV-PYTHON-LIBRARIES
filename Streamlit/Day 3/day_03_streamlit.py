import streamlit as st
import pandas as pd

# set page_config
st.set_page_config(
    page_title="Sales App",
    page_icon=":material/bar_chart:",
    layout="wide",
    initial_sidebar_state='expanded'
)

st.sidebar.title("Filters")
region=st.sidebar.selectbox("Region",["All","North","South","East","West"])

with st.sidebar:
    year=st.radio("Year",[2025,2026])

st.title("Main Area")
st.write(f"Selected : {region} , {year}")

st.divider()

# Columns
a,b,c=st.columns(3,border=True)
a.metric("Sales","Rs 3.2 cr" ,"+12%")
b.metric("Orders",'1200','+8%')
c.metric("Returns",'34','-5%')

# Width in Ratio
left,right=st.columns([2,1],gap='large',border=True)
with left:
    st.subheader("Chart Area")
    st.line_chart([3,4,2,8,7])

with right:
    st.subheader("Controls")
    st.selectbox("Metric",["Sales","Profit"])
    st.button("Refresh")

# Vertical_alignment
x,y=st.columns(2,vertical_alignment="bottom")
x.text_input("Search")
y.button("Go")
st.divider()

# Tabs & expander
df=pd.DataFrame({"Months":["Jan","Feb","March"], "Sales":[120,150,170]})

# Tabs 
tab1,tab2,tab3=st.tabs(["Charts","Table","Notes"])
with tab1:
    st.bar_chart(df,x="Months",y="Sales")

with tab2:
    st.dataframe(df,hide_index=True)

with tab3:
    st.write("Q1 has how much sales.")

# Expander : 
with st.expander("Raw Data"):
    st.write(df)

with st.expander("Instructions",expanded=True,icon=":material/info:"):
    st.write("1. Upload Your File\n 2.Apply Filter\n3.Download Report")

st.divider()

# COnatiner & Emply cells
import time

with st.container(border=True):
    st.subheader("Profile Card")
    st.write("Ayush | Codesquadz Trainer")
top=st.container()
st.write("This is new Line")
top.info("This is shown before the conatiner")

# Empty
# placeholder=st.empty()
# for i in range(5,0,-1):
#     placeholder.metric("Countdown",i)
#     time.sleep(1)
# placeholder.success("Done")

# # Progress Bar
# bar=st.progress(0,text="loading....")
# for p in range(0,101,25):
#     bar.progress(p,text=f"Loading {p}%")
#     time.sleep(3)

st.divider()

with st.popover("Chart Settings"):
    kind=st.radio("Type",["Line","Bar"])
    show_grid=st.checkbox("Show Values",value=True)

data=[9,5,10,3,2,5]
if kind=="Line":
    st.line_chart(data)
else:
    st.bar_chart(data)
if show_grid:
    st.write(data)