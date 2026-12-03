import streamlit as st
import pandas as pd

st.title("Hello streamllit")
st.write(":streamlit: This is my first streamlit app")
st.text("This is a simple text input example")

name = st.text_input("Enter your name:")
if st.button("great"):
    st.success(f"Hello {name}")
    
upload_file = st.file_uploader("Upload a CSV file", type=["csv"])
if upload_file:
    df = pd.read_csv(upload_file)
    #st.write("Dataframe:")
    st.dataframe(df)
    
    
st.header("This is header")
st.subheader("this is a subheader")
st.markdown("""**Bold**, *Italic*, `code`, [Link](https://www.streamlit.io/)""")    
st.code("for i in range(5): print(i)", language="python")


st.text_input("whats ur name?")
st.text_area("whats ur location?")
st.number_input("pick a number",min_value=0,max_value=100)
st.slider("choose a range",0,100)
st.selectbox("choose a fruit",["apple","banana","mango"])
st.multiselect("choose multiple fruits",["apple","banana","mango"])
st.radio("option one", ["option a","option b"])
st.checkbox("i agree to the terms and conditions")


option = st.radio("Choose an option", ["show chart", "show table"])
if option == "show chart":
    st.write("This is a chart")
else: 
    st.write("This is a table")
    
    
with st.form("login form"):
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    submit_button = st.form_submit_button("Login")
    
    if submit_button:
        st.success(f"Logged in as {username}!")
        
