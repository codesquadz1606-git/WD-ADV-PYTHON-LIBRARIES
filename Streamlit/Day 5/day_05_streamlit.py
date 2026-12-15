import streamlit as st
import pandas as pd
import plotly.express as px

# df=pd.DataFrame({
#     "Task": ["Pandas", "SQL", "Streamlit"],
#     "Owner": ["Aman", "Priya", "Rahul"],
#     "Progress": [80, 45, 20],
#     "Fee": [4999, 2999, 3999],
#     "Done": [False, False, False],
# })

# edited=st.data_editor(
#     df,
#     num_rows="dynamic",
#     hide_index=True,
#     column_config={
#         "Owner":st.column_config.SelectboxColumn("Owner",options=["Aman","Priya","Rahul"]),
#         "Progress":st.column_config.ProgressColumn("Progress",min_value=0,max_value=100,format="%d%%"),
#         "Fee":st.column_config.NumberColumn("Fee",format="Rs %d",min_value=0),
#         "Done":st.column_config.CheckboxColumn("Done?")
#     }
# )

# st.write("We can Edit our data")
# st.dataframe(edited,hide_index=True)
# st.metric("Total fee", f"Rs {edited['Fee'].sum():,}")


st.set_page_config(page_title="CSV Explorer",layout='wide')
st.title("CSV Explorer")

file=st.sidebar.file_uploader("Upload Csv/Excel",type=["csv","xlsx"])
if file is None:
    st.info("Upload your File in Sidebar tab")
    st.stop()

with st.spinner("Reading the file...."):
    df=pd.read_csv(file) if file.name.endswith(".csv") else pd.read_excel(file)
    
num_cols=df.select_dtypes("number").columns.tolist()
cat_cols=df.select_dtypes(exclude='number').columns.tolist()

# filters
st.sidebar.header("Filters")
for col in cat_cols[:9]:
    option=sorted(df[col].dropna().astype(str).unique())
    chosen=st.sidebar.multiselect(col,option)
    if chosen:
        df=df[df[col].astype(str).isin(chosen)]

c1,c2,c3=st.columns(3)
c1.metric("Rows",f"{len(df)}")
c1.metric("Columns",df.shape[1])
c1.metric("Missing Values",int(df.isna().sum().sum()))

tab1,tab2,tab3=st.tabs(["Data","Summary","Chart"])
with tab1:
    st.dataframe(df)
with tab2:
    st.dataframe(df.describe(include="all"))
with tab3:
    if not num_cols:
        st.warning("No Data for display Chart")
    else:
        kind = st.radio("Chart", ["Bar", "Line", "Histogram", "Scatter"], horizontal=True)
        y = st.selectbox("Value column", num_cols)
        if kind == "Histogram":
            fig = px.histogram(df, x=y)
        elif kind == "Scatter":
            x = st.selectbox("X column", num_cols)
            fig = px.scatter(df, x=x, y=y)
        else:
            x = st.selectbox("Group by", cat_cols or num_cols)
            grouped = df.groupby(x, as_index=False)[y].sum()
            fig = px.bar(grouped, x=x, y=y) if kind == "Bar" else px.line(grouped, x=x, y=y)
        st.plotly_chart(fig)
st.download_button("Download filtered data", df.to_csv(index=False).encode(), "filtered.csv")