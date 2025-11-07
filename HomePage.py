import streamlit as st
import pandas as pd
import time

@st.dialog("login Dialog")
def login():
    username = st.text_input("Enter your username")
    password = st.text_input("Enter your password")

    if st.button("Login"):
       st.success(f"Welcome back {username}")


st.title("Sample title")
st.header("Sample header")
st.subheader("Subheader")

st.write("Hello World")
st.write("Mumbi")
st.code("""
import streamlit as st
st.title("Sample title")
st.header("Sample header")
st.subheader("Subheader")
st.write("Hello World")
st.write("Mumbi")
""")
with st.echo():
    st.write("This is an st.echo() implementation")

st.divider()
st.write("A word")
st.write("---------------------")

df= pd.read_csv("StudentPerformanceFactors.csv")
st.dataframe(df.head())

st.subheader("Editable dataframe")
edited_df =  st.data_editor(df)

st.dataframe(edited_df)

st.metric("Temperature","28 °C ","3 °C")
st.metric("Humidity", "65 %", "-5 %")

submit_button = st.button("Submit")
if submit_button:
    st.write("Button Clicked")

st.write("What was your experience like at emobilis")
emobilis_feedback = st.feedback()

st.write(emobilis_feedback)

if emobilis_feedback == 1:
    st.write("Thank you for your positive feedback.")
elif emobilis_feedback == 0:
    st.write("Thank you for your feedback. We hope to improve next time.")
st.write("Please rate our services.")
stars_ratings= st.feedback("stars")
if stars_ratings:
    if stars_ratings==0:
        st.write("We will try our best to improve our services")
    elif stars_ratings==1:
        st.write("Thank you for your positive feedback.")
    elif stars_ratings == 2:
        st.write("Glad to hear on your good experience.")
    elif stars_ratings == 3:
        st.write("We are thrilled you enjoyed our services.")
    elif stars_ratings == 4:
        st.write("Awesome. We cannot wait to serve you again.")

terms_checkbox = st.checkbox("I agree to terms and conditions")
st.toggle("Enable Notifications")

gender = st.radio("Select your Gender", ("Male", "Female"))

country=st.selectbox("Select your country:",["","Kenya","Uganda","Tanzania","Burundi"])

python_libraries=st.multiselect("Select your Python Libraries",["","Pandas","Numpy","Seaborn","Matplotlib"])
st.write(python_libraries)

cloth_size= st.select_slider("Select the shirt size:",["S","M","L","XL","XXL"])
st.write(cloth_size)

user_age=st.number_input("Enter your age:",min_value=0,max_value=100,value=25)

years_of_experience=st.slider("Enter your years of experience:",min_value=0,max_value=100,value=10)

appointment_date=st.date_input("Select appointment date")
appointment_time=st.time_input("Select appointment time")

full_name =st.text_input("Enter your full name")
st.write(f"Hello {full_name}!")

st.text_area("Describe your experience with eMobilis Training Institute:",height=300)

uploaded_photo=st.file_uploader("Upload your profile picture",type=["png","jpeg","avif"])
st.write(uploaded_photo)

profile_photo=st.camera_input("Take a photo that will be used")

st.image(profile_photo)

st.color_picker("Pick your favourite color")

col1,col2,col3=st.columns(3)
with col1:
    st.write("This is column 1")
with col2:
    st.write("This is column 2")
with col3:
    st.write("This is column 3")

#login()
with st.expander("Click to view more details on the contract"):
    
    favourite_color=st.selectbox("Select your favourite color",["Black","White","Grey","Brown","Blue"])
    st.write(f"You selected {favourite_color}")
    st.write("Some info here")
    st.write("Some info here")
    st.write("Some info here")
    st.write("Some info here")
    st.write("Some info here")
    st.write("Some info here")

with st.spinner("Loading ......."):
    time.sleep(5)
    st.write("Download complete")

st.snow()
st.balloons()

st.success("Operation completed successfully")
st.info("This is some information for you")
st.warning("This is a warning message")
try:
    st.error("This is an error message")
except Exception as e:
     st.error(f"An error has occurred: {e}")

st.toast("This is a toast notification!", duration=5, icon="🤓")

st.write("I am so happy today:smiley:")