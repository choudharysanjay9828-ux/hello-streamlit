import streamlit as st  # type: ignore[import-not-found]

st.title("Mera pehla app")
name = st.text_input("Aapka naam kya hai?")

if st.button("Submit"):
    st.write(f"Hello, {name}!")