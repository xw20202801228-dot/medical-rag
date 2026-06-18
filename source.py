def format_source(doc):
    source = doc.metadata.get("source", "未知来源")
    page = doc.metadata.get("page", 0) + 1
    return f"{source} 第{page}页"

def get_source(doc):
   return list(dict.fromkeys(map(format_source, doc)))

