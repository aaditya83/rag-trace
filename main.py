from fastapi import FastAPI
from model.model import Trace as trace
from langfuse import get_client
import os

client = get_client()

app=FastAPI()

@app.get("/")
def root():
    return {"message": "Hello World"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.post("/traces")
def traces(data: trace):
    obs=client.start_observation(
        as_type="generation",
        name="chatbot-trace",
        input=data.question,
        output=data.answer,
        metadata={"latency": data.latency}
    )
    obs.end()
    client.flush()
    return {"message": "Trace sent to Langfuse successfully"}