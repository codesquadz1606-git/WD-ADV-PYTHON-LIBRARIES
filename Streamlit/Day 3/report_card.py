import pandas as pd
import streamlit as st

st.set_page_config(page_title="Report Card", layout="wide")

marks = pd.DataFrame({
"Student": ["Aman"] * 4 + ["Priya"] * 4 + ["Rahul"] * 4,
"Subject": ["Maths", "Science", "English", "Computer"] * 3,
"Marks": [85, 78, 70, 92, 92, 88, 81, 95, 67, 72, 75, 80],
})

with st.sidebar:
    st.header("Select")
    student = st.selectbox("Student", marks["Student"].unique())
    pass_mark = st.slider("Pass marks", 30, 50, 40)

s = marks[marks["Student"] == student]
st.title(f"Report card: {student}")

c1, c2, c3, c4 = st.columns(4)
c1.metric("Total", f"{s['Marks'].sum()} / 400")
c2.metric("Percentage", f"{s['Marks'].mean():.1f}%")
c3.metric("Best subject", s.loc[s["Marks"].idxmax(), "Subject"])
c4.metric("Result", "PASS" if (s["Marks"] >= pass_mark).all() else "FAIL")
tab1, tab2 = st.tabs(["Chart", "Marks table"])

with tab1:
    st.bar_chart(s, x="Subject", y="Marks")
with tab2:
    st.dataframe(s[["Subject", "Marks"]], hide_index=True)
with st.expander("Class comparison"):
    st.dataframe(marks.pivot_table(index="Student", columns="Subject", values="Marks"))
