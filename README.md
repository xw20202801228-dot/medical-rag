# 医疗知识库问答系统

## 项目介绍

本项目是一款**企业级医疗知识库RAG问答系统**，基于主流大模型应用开发技术栈构建。系统针对医疗专业文档场景，实现文档解析、文本切片、向量存储、智能检索、大模型问答全流程能力，可精准基于私有医疗知识库作答，有效解决通用大模型医疗问答数据滞后、专业性不足、无依据输出等问题，适用于企业内部医疗咨询、医护辅助答疑、医疗知识科普等场景。

## 技术栈

- **开发语言**：Python

- **大模型应用框架**：LangChain

- **大模型服务**：OpenAI

- **向量数据库**：Chroma

- **后端服务框架**：FastAPI

- **前端可视化页面**：Streamlit

## 项目架构

系统采用标准RAG检索增强生成架构，从医疗文档解析到智能问答输出，全流程轻量化、高效化，核心流程如下：

PDF 医疗文档 → 文本Chunk切片 → Embedding向量嵌入 → Chroma向量数据库存储 → 检索器\(Retriever\)相似度检索 → LLM大模型推理 → 生成精准问答答案

## 环境安装

克隆项目到本地后，安装项目所需全部依赖库：

```Plain Text
pip install -r requirements.txt
```

## 项目配置

在项目环境变量或配置文件中，配置OpenAI密钥，用于调用大模型接口：

```Plain Text
OPENAI_API_KEY=xxx
```

## 项目启动

### 1\. 启动后端API服务

```Plain Text
uvicorn api:app --reload
```

### 2\. 启动前端交互页面

```Plain Text
streamlit run app.py
```

## 项目截图

![img.png](img.png)


