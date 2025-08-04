import streamlit as st
from PIL import Image

def image_to_grayscale(image):
    # Create a pillow image instance
    img = Image.open(image)

    # Convert the pillow image to grayscale
    gray_image = img.convert("L")

    # Render the grayscale image to the webpage
    st.image(gray_image)

st.title("Image handling app")
st.subheader("Colored Images to Grayscale converter")

uploaded_image = st.file_uploader("Upload an image")

with st.expander("Start Camera"):
    # start the camera
    camera_image = st.camera_input("camera")

# camera_image is not None
if camera_image:
    image_to_grayscale(camera_image)
if uploaded_image :
    image_to_grayscale(uploaded_image)

