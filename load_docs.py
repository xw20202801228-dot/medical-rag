from langchain_community.document_loaders import Docx2txtLoader,TextLoader, PyPDFLoader

def load_document(file_path):
    if file_path.endswith(".pdf"):
        loader = PyPDFLoader(file_path)

    elif file_path.endswith(".txt"):
        loader = TextLoader(file_path, encoding='utf-8')

    elif file_path.endswith(".docx"):
        loader = Docx2txtLoader(file_path)

    else:
        raise Exception(
            "不支持的文件类型"
        )
    docs=loader.load()
    print(f"✅ 成功加载 {len(docs)} 页文档")
    return docs



if __name__ == "__main__":
    docs = load_document("data/medical.txt")
    # 可选：打印第一页前200字符预览
    if docs:
        print(docs[0].page_content[:200])
