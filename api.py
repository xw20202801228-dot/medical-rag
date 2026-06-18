from fastapi import FastAPI
from  rag import answer_question

app = FastAPI()
from pydantic import BaseModel

class ChatRequest(BaseModel):

    question:str
@app.post("/chat")
def chat(req: ChatRequest):

    answer = answer_question(
        req.question
    )

    return answer