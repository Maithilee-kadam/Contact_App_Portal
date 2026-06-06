import requests
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Contact App Portal",
    page_icon="📩"
)

st.title("Contact App Portal")
st.write("Click on the button below to fetch users data")
if st.button("Fetch Contacts"):
    response = requests.get("https://jsonplaceholder.typicode.com/users")
    users = response.json()
    
    users_data = []
    for user in users:
        users_data.append({
            "ID": user["id"],
            "Name": user["name"],
            "Username": user["username"],
            "Email": user["email"],
            "Website": user["website"]
        })

    df=pd.DataFrame(users_data)
    st.subheader("Fetched Contacts")
    st.dataframe(df)
    