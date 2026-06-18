# rag.py
import os
from dotenv import load_dotenv
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_openai import ChatOpenAI

# 加载 .env 文件中的环境变量（推荐存放 API Key）
load_dotenv()

# 配置
EMBEDDING_MODEL = "shibing624/text2vec-base-chinese"
CHROMA_PATH = "./chroma_db"
# 阿里云百炼支持的模型（二选一）
LLM_MODEL = "deepseek-v4-pro"   # 或 "qwen-plus"

# def get_retriever():
#     """加载向量库，返回检索器"""
#     embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)
#     vectorstore = Chroma(
#         persist_directory=CHROMA_PATH,
#         embedding_function=embeddings
#     )
#     retriever = vectorstore.as_retriever(search_kwargs={"k": 3})
#     return retriever
def get_retriever():
    embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)
    vectorstore = Chroma(
        persist_directory=CHROMA_PATH,
        embedding_function=embeddings
    )
    retriever = vectorstore.as_retriever(
        search_type="mmr",
        search_kwargs={"k": 3}
    )
    return retriever

def get_llm():
    """获取大模型实例"""
    api_key = os.getenv("DASHSCOPE_API_KEY")
    if not api_key:
        raise ValueError("❌ 请设置环境变量 DASHSCOPE_API_KEY")
    llm = ChatOpenAI(
        openai_api_key=api_key,
        openai_api_base="https://dashscope.aliyuncs.com/compatible-mode/v1",
        model=LLM_MODEL,
        temperature=0.1,   # 医疗场景建议低温度
    )
    return llm



def answer_question(question: str):
    """RAG 问答主流程"""
    retriever = get_retriever()
    llm = get_llm()

    # 检索相关文档
    docs = retriever.invoke(question)
    #检索块数
    retrieved_chunks = len(docs)
    #引用溯源
    from source import get_source
    sources = get_source(docs)

    # 拼接上下文
    context = "\n\n".join(doc.page_content for doc in docs)

    # 构造提示词
    prompt = f"""
    你是医疗助手。

    只能根据提供资料回答。

    如果资料中没有答案：

    请回答：

    "知识库中未找到相关内容"

    资料：
    {context}

    问题：
    {question}
    """

    # 调用大模型
    response = llm.invoke(prompt)
    answer = response.content
    # 关键：检测 LLM 是否认为资料不足
    no_answer_keywords = [
        "无法回答", "资料不足", "没有相关信息",
        "无法提供", "没有提及", "资料中未","未找到"
    ]
    if any(kw in answer for kw in no_answer_keywords):
        # 资料不足，拒绝回答，不显示来源
        return {
            "answer": answer,  # 或者替换为统一话术
            "sources": []
        }
    result = {
        "answer": answer,
        "sources": sources,
        "retrieved_chunks": retrieved_chunks,
    }
    return result

if __name__ == "__main__":
    test_questions = [
        "阿司匹林副作用？"
    ]
    for q in test_questions:
        print(f"❓ 问题：{q}")
        print(f"💡 回答：{answer_question(q)}\n")
        print("-" * 60)