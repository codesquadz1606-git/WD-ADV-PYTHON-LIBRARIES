import streamlit as st


# if "count" not in st.session_state:
#     st.session_state.count=0
# if st.button("+1"):
#     st.session_state.count +=1
# if st.button("Reset"):
#     st.session_state.count =0

# st.metric("Count",st.session_state.count)

# Callback : It is a function that execute before rerun .

# if 'cart' not in st.session_state:
#     st.session_state.cart=[]

# def add_item(item,price):
#     st.session_state.cart.append({'item':item,'price':price})

# def clear_cart():
#     st.session_state.cart=[]

# st.button("Add Pizza (Rs360)",on_click=add_item,args=("Pizza",360))
# st.button("Add Burger (Rs 150)",on_click=add_item,args=("Burger",150))
# st.button("Clear Cart",on_click=clear_cart)

# def show_change():
#     st.session_state.msg=f"Name the city {st.session_state.city}"

# st.selectbox("Delivery City",["Delhi","Mumbai","pune","hyderabad"],key="city",on_change=show_change)


# if 'msg' in st.session_state:
#     st.caption(st.session_state.msg)

# st.write(st.session_state.cart)

# sum1=0
# for x1 in st.session_state.cart:
#     sum1+=x1['price']
# st.write(sum1)

# st.metric("Total",f"Rs {sum(x['price'] for x in st.session_state.cart)}")


with st.form("admission_form",clear_on_submit=True):
    st.subheader("Admission Form")
    name=st.text_input("Name")
    course=st.selectbox("Course",["Btech Cse","Btech Civil","Btech Mech","Btech ECE"])
    fee_paid=st.number_input("Fee Paid",min_value=0,step=50000)
    agree=st.checkbox("I agree Terms & condition")
    submitted=st.form_submit_button("Sumbit",type="primary")

if submitted:
    if not name or not agree:
        st.error("Name & Agreement is required")
    else:
        st.success(f"{name} has taken admission in {course}. Fee Paid : Rs {fee_paid}/-")