import streamlit as st
import requests
st.title(
    "🏥 医疗RAG助手"
)
st.divider()
st.write(
    "欢迎使用RAG问答系统"
)
st.divider()
question = st.text_input(
    "请输入问题"
)
st.markdown(
"""
上传医疗知识库后，
可进行智能问答。
"""
)
if st.button(
    "发送"
):
    with st.spinner(
            "正在查询..."
    ):
        response = requests.post(
            "http://127.0.0.1:8000/chat",

            json={
                "question":question
            }
        )


    data = response.json()

    st.write(
        data["answer"]
    )
    st.subheader(
        "来源"
    )

    for source in data["sources"]:
        st.write(source)