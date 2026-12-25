import streamlit as st
import re
from collections import Counter

st.set_page_config(page_title="SOC L1 Detector", layout="centered")
st.title("SOC L1 - Brute Force Detector")

st.write("Upload auth.log to detect brute force attacks")

threshold = st.slider("Attack threshold", 2, 10, 3)
file = st.file_uploader("Upload log file", type=["log", "txt"])

if file:
    lines = file.read().decode("utf-8", errors="ignore").splitlines()
    st.success(f"File loaded: {len(lines)} lines")
    
    ips = []
    for line in lines:
        if "Failed" in line or "Invalid" in line:
            m = re.search(r"(\d+\.\d+\.\d+\.\d+)", line)
            if m:
                ips.append(m.group(1))
    
    if ips:
        counter = Counter(ips)
        for ip, count in counter.items():
            if count >= threshold:
                st.error(f"Brute Force from {ip} - {count} attempts")
        st.bar_chart(counter)
    else:
        st.info("No attacks found")
else:
    st.info("Waiting for file upload")