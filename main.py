from fastapi import FastAPI
from model.model import Trace as trace
from langfuse import client
import os

client = get_client(base_url=os.getenv("LANGFUSE_BASE_URL"), 
                    public_key=os.getenv("LANGFUSE_PUBLIC_KEY"), 
                    secret_key=os.getenv("LANGFUSE_SECRET_KEY"))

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