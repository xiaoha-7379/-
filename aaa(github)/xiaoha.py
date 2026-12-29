import streamlit as st
import time

from 测试1 import Knowledge

st.title("我喜欢你")
file = st.file_uploader(
    "你好:",
    type=["png", "jpg", "jpeg", "txt"],
    accept_multiple_files=False,
)
aaa=Knowledge()
if "count" not in st.session_state:
    st.session_state["count"] = 0
if file is not None:
    name = file.name
    type = file.type
    size = file.size / 1024
    st.subheader(name, "文件名")
    st.write(f"{size:.2f},KB,type,”人人都爱周思琪“")
    text = file.getvalue().decode("utf-8")
    st.write("不许偷看")
    st.session_state["count"] += 1
    with st.spinner("别着急啊，你没急吧"):
        time.sleep(1)
        result=aaa.upload_by_str(text,name)
        st.session_state["count"] = 1
        st.write(result)
print("a")
