"""Streamlit UI to upload commission.txt and download commission v2.txt."""

import streamlit as st

from calculate_commission import calculate_commissions

st.set_page_config(page_title="Sales Commission", page_icon="💼")
st.title("Sales Commission Calculator")
st.write(
    "Upload a `commission.txt` file with **Name** and **Sales** columns. "
    "Commission is 1% for 0–30000, 2% for 30001–50000, and 3% for 50001 and above."
)

uploaded = st.file_uploader("Upload commission.txt", type=["txt"])

if uploaded is not None:
    text = uploaded.getvalue().decode("utf-8")
    try:
        rows, result_text = calculate_commissions(text)
    except ValueError as exc:
        st.error(str(exc))
    else:
        st.subheader("Result")
        st.dataframe(rows, use_container_width=True)
        st.download_button(
            label="Download commission v2.txt",
            data=result_text,
            file_name="commission v2.txt",
            mime="text/plain",
        )
else:
    st.info("Upload a file to calculate commissions.")
