"""Streamlit UI for greeting.py."""

import streamlit as st

from greeting import greeting_messages

st.set_page_config(page_title="Greeting", page_icon="👋")
st.title("Greeting")
st.write("Enter your name and age.")

with st.form("greeting_form"):
    name = st.text_input("Name")
    age = st.text_input("Age")
    submitted = st.form_submit_button("Greet me")

if submitted:
    if not name.strip():
        st.warning("Please enter your name.")
    elif not age.strip():
        st.warning("Please enter your age.")
    else:
        messages = greeting_messages(name, age)
        st.success(messages[0])
        for extra in messages[1:]:
            st.info(extra)
