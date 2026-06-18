# vector_store.py
import os
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from load_docs import load_document
from split_docs import split_documents

# 嵌入模型（中文优化）
EMBEDDING_MODEL = "shibing624/text2vec-base-chinese"
# 向量库持久化路径
CHROMA_PATH = "./chroma_db"

def create_vector_store(chunks, persist_dir=CHROMA_PATH):
    """创建 Chroma 向量库并持久化"""
    embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)

    # 如果目录已存在，先清空（可选，避免重复追加）
    if os.path.exists(persist_dir):
        import shutil
        shutil.rmtree(persist_dir)
    # db = Chroma.from_documents(
    #     documents=chunks,
    #     embedding=embeddings,
    #     persist_directory=persist_dir
    # )
#修改 vector_store.py 中创建 Chroma 的代码，指定使用余弦相似度（这样阈值才符合直觉），然后在检索器里加上 score_threshold。
    db = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=persist_dir,
        collection_metadata={"hnsw:space": "cosine"}  # 关键：改用余弦空间
    )
    print(f"✅ 向量库已保存到 {persist_dir}")
    return db

if __name__ == "__main__":
    docs = load_document("data/medical.txt")
    chunks = split_documents(docs)
    create_vector_store(chunks)