from llm import ask_llm
from fastapi import FastAPI
from pydantic import BaseModel, Field, field_validator

app = FastAPI()


class ChatRequest(BaseModel):
    message: str = Field(min_length = 1 ,max_length = 2000)


    @field_validator("message")
    @classmethod
    def not_blank(cls, value: str) -> str:
        value = value.strip()

        if not value:
            raise ValueError("message cannot be blank")

        return value


@app.get("/health")
def health():
    return {"status": "ok"}


@app.post("/chat")
def chat(req: ChatRequest):
    answer = ask_llm(req.message)
    return {"answer": answer}