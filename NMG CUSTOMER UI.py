import streamlit as st
import sqlite3
from PIL import Image

#Load and show logo/image
image = Image.open("image.jpg")  # Replace with your image file
st.image(image, width=700)
st.title("🧑‍💻 NMG CUSTOMER LOG IN FORM")

#Form
st.subheader("Please fill in your details:")
first_name = st.text_input("First Name")
last_name = st.text_input("Last Name")
age = st.number_input("Age", min_value=1, max_value=120)
phone = st.text_input("Phone Number")
region = st.selectbox("Region", ["Dar es Salaam", "Arusha", "Dodoma", "Mwanza", "Mbeya", "Other"])
sex = st.radio("Sex", ["Male", "Female", "Other"])

#Create DB
conn = sqlite3.connect('customers.db')
c = conn.cursor()
c.execute('''CREATE TABLE IF NOT EXISTS customers 
             (first_name TEXT, last_name TEXT, age INT, phone TEXT, region TEXT, sex TEXT)''')
conn.commit()

#Submit
if st.button("Submit"):
    if all([first_name, last_name, phone]):
        c.execute("INSERT INTO customers VALUES (?, ?, ?, ?, ?, ?)", 
                  (first_name, last_name, age, phone, region, sex))
        conn.commit()
        st.success("✅ Data saved successfully!")
    else:
        st.warning("Fill in all required fields.")

conn.close()