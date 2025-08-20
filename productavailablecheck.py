import requests
from lxml import html
import streamlit as st

def check(url):
    headers = {"User-Agent": "Mozilla/5.0"}
    page = requests.get(url, headers=headers)

    if page.status_code != 200:
        return False

    doc = html.fromstring(page.content)
    raw_availability = doc.xpath('//div[@id="availability"]//text()')
    availability = "".join(raw_availability).strip() if raw_availability else None
    return True if availability and ("In stock" in availability or "left in stock" in availability) else False


# Streamlit frontend
st.title("🛒 Amazon Product Availability Checker")

url = st.text_input("Paste Amazon product link:")

if st.button("Check Availability"):
    if url:
        result = check(url)   # call backend function
        if result:
            st.success("✅ Item is available!")
        else:
            st.error("❌ Item is NOT available.")
