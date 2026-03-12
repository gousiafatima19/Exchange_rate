import streamlit as st
 
st.title("ExCHANGE RATE API")
base_currency = st.text_input("Enter base currency")
target_currency = st.text_input("Enter target currency")
is_clicked = st.button("search",use_container_width=True, type = "primary")
if is_clicked :
    import requests
    res = requests.get(f"https://api.exchangerate-api.com/v4/latest/{base_currency}")
 
    if res.status_code == 200:
        data = res.json()
        rates = data['rates']
 
    if target_currency in rates:
        exchange_rate = rates[target_currency]
        st.write(f"{base_currency} → {target_currency} = {exchange_rate}")
    else:
        st.write("Invalid target currency.")