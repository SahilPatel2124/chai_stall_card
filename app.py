import streamlit as st
import datetime

st.title("☕ Shree Chai Point")

st.header("Menu")

st.write("Last updated:", datetime.datetime.now().strftime('%H:%M:%S'))

st.markdown("""
- **Masala Chai** - ₹30
- **Special Ginger Tea** - ₹25
- Cutting Chai - ₹10
- Green Tea - ₹30
- Coffee - ₹35
- Chocolate Tea - ₹40
- Lemon Tea - ₹35
""")
st.write("Opening Hours: 7:00 AM to 10:00 PM")

st.caption("Thank you for visiting Shree Chai Point!")
