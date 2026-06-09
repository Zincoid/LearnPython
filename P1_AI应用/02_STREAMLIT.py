import streamlit as st

# 页面
st.set_page_config(
    page_title="Ex-stream-ly Cool App",
    page_icon="🧊",
    layout="wide",
    initial_sidebar_state="expanded",
    menu_items={
        'Get Help': 'https://www.extremelycoolapp.com/help',
        'Report a bug': "https://www.extremelycoolapp.com/bug",
        'About': "# This is a header. This is an *extremely* cool app!"
    }
)

# 标题
st.title("Streamlit App")
st.header("Streamlit App")
st.subheader("Streamlit App")

# 文本
st.write("Text_01")
st.write("Text_02")

# 图片
st.logo("resource/logo.jpg")
st.image("resource/picture.png")

# 视频
st.video("resource/video.mp4")

# 音频
st.audio("resource/audio.mp3")

# 表格
data = {
    "id": [0, 1],
    "name": ["Zincoid", "Ray"],
    "gender": ["male", "female"]
}
st.table(data)

# 输入
user_input = st.text_input("Input Text:")
# user_input = st.text_input("Input Password:", type="password")
st.write(f"Your Input: {user_input}")

# 按钮
user_selection = st.radio("Input Selection:", ["Selection 1", "Selection 2"], index=None)
st.write(f"Your Selection: {user_selection}")
