import streamlit as st
import qrcode
from io import BytesIO

st.title("QR Code Generator")
data = st.text_input("Enter text or URL:")

if data:
    img = qrcode.make(data)
    buf = BytesIO()
    img.save(buf, format="PNG")
    st.image(buf.getvalue(), caption="Your QR Code")
    st.download_button("Download QR", buf.getvalue(), "qrcode.png", "image/png")
