from pydantic import BaseModel

class Trace(BaseModel):
    question: str
    answer: str
    latency: float