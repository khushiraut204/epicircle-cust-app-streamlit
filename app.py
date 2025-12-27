import streamlit as st

st.title("Epicircle Customer App")
st.write("Live demo of Epicircle Customer App")

# Login example
username = st.text_input("Username")
password = st.text_input("Password", type="password")
if st.button("Login"):
    st.success(f"Logged in as {username}")

# Pickup list example
st.header("Pickup List")
pickups = ["Pickup 1: Address A", "Pickup 2: Address B", "Pickup 3: Address C"]
st.write(pickups)
