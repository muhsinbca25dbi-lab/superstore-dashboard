import streamlit as st

# Page Title
st.title("👤 Muhsin CK")

# About Me Section
st.header("About Me", divider="blue")

st.write("""
Hi, I am Muhsin CK from Kozhikode, Kerala.
I am 18 years old and currently studying BCA with AI.
I am interested in business, technology, and software development.
My dream is to become a successful IT professional and entrepreneur.
""")

# Skills Section
st.header("Skills", divider="green")

st.markdown(
    "- **Python** Programming\n"
    "- Streamlit Dashboard Development\n"
    "- Data Analysis with Pandas\n"
    "- HTML, CSS, and JavaScript\n"
    "- Problem Solving\n"
    "- Business and Entrepreneurship"
)

# Favourite Snippet
st.subheader("Favourite Snippet", help="A pattern I use often")

st.code("""
import pandas as pd

df = pd.read_csv("data.csv")
print(df.head())
""", language="python")

# Formula
st.latex(r'E = mc^{2}')

# Contact Section
st.header("Contact", divider="orange")

st.write("📍 Kozhikode, Kerala")
st.write("📧 muhsinck@gmail.com")
st.write("📱 +91 6235911320")

# Footer
st.markdown("---")
st.caption("Built with Streamlit · Day 1 Project · 2026")
