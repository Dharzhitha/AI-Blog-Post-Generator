import streamlit as st
import google.generativeai as genai
m=genai.GenerativeModel("gemini-2.5-flash")
genai.configure(api_key="AQ.Ab8RN6K5y44BiDgwKucPTeIqI66YIJ54W6Cd-WD1xAkLcie1-A")
st.title("AI Blog Post Generator")
topic=st.text_input("Blog Topic")
tone="Professional"
if topic:
    p=f"Write a complete blog on {topic} with title, headings and {tone} tone."
    r=m.generate_content(p)
    st.write(r.text)