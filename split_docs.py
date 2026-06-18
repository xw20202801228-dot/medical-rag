from langchain_text_splitters import RecursiveCharacterTextSplitter
from load_docs import load_document


def split_documents(docs, chunk_size=500, chunk_overlap=50):
    """将文档切分为小块"""
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", "。", "！", "？", "；", "，", " ", ""]
    )
    chunks = text_splitter.split_documents(docs)
    print(f"✅ 切分为 {len(chunks)} 个文本块")
    return chunks


if __name__ == "__main__":
    docs = load_document("data/medical.pdf")
    chunks = split_documents(docs)
    for i, chunk in enumerate(chunks[:3]):
        print(f"--- Chunk {i+1} ---")
        print(chunk.page_content[:150])
        print()