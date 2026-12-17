import streamlit as st
st.write("Admin Password","admin_password" in st.secrets['auth'])

# pwd=st.secrets['auth']['admin_password']
# st.write(pwd)

conn=st.connection('sql')
df=conn.query("SELECT * FROM employees",ttl=60)
st.dataframe(df,hide_index=True)

dept=st.selectbox("Department",df['department'].unique())
filtered=conn.query("SELECT * FROM employees WHERE department = :d",params={"d":dept},ttl=0)
st.dataframe(filtered,hide_index=True)