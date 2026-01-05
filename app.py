import streamlit as st

st.title("My First ***ML Project***") # Displays a large title
st.header("A Header")
st.subheader("A Subheader")

st.write("Hello, *world!* This is a generic write command.") # Can write most objects

st.markdown("_This lavkesh_ is some") # Format text using Markdown

st.code("""
# Python code block
for i in range(3):
    print(f"Loop iteration {i}")
""") # Display a code block
number = st.slider("Pick a number", 0, 100,50) # Returns the current value of the slider
st.write(f"You selected: {number}")
st.selectbox("Male",['M','F'])
if st.button(" to predict "):
    st.write("you clicked")