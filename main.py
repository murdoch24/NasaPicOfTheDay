import streamlit as st
import requests

# Endpoint with api key
api_key = "PpWQyWZ2u4B1I7aEMDI8sDtefPEhZJjDnxxmrDFD"
url = f"https://api.nasa.gov/planetary/apod?api_key={api_key}"

# Make a request
request = requests.get(url)

# Create a dictionary with data
content = request.json()

# Extract the title, image url and description
title = content['title']
img_url = content['hdurl']
description = content['explanation']

# Streamlit set up of website
st.title(title)
st.image(img_url)
st.write(description)



