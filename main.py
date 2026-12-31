from fastapi import FastAPI
from model.model import Trace as trace,EmbeddingTrace,PDFExtractionTrace,PDFProcessingTrace,
FAISSIndexTrace,QueryEmbeddingTrace,FAISSSearchTrace,RelevanceEvaluationTrace,ResponseGenerationTrace,
AnswerEvaluationTrace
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
    with client.start_as_current_observation(
        as_type="span",
        name="PDF-RAG-Request",
        input=data.question
    ) as parent:
        # Child functions will be called here
        pass

@app.post("/traces/embedding_extraction")
def embedding_extraction(data: EmbeddingTrace):
    with client.start_as_current_observation(
        as_type="span",
        name="Embedding Extraction",
        input={
            "total_chunks": data.total_chunks
        }
    ) as trace:
        trace.update(
            output={
                "embedding_dimensions": data.dim
            },
            metadata={
                "embedding_time_seconds": data.latency
            }
        )
    client.flush()
    return {"status": "success"}

@app.post("/traces/query_embedding")
def query_embedding(data: QueryEmbeddingTrace):
    with client.start_as_current_observation(
        as_type="span",
        name="Query Embedding",
        input={
            "question": data.question
        }
    ) as trace:
        trace.update(
            output={
                "embedding_dimensions": data.embedding_dimensions
            },
            metadata={
                "embedding_time_seconds": data.latency
            }
        )
    client.flush()
    return {"status": "success"}

@app.post("/traces/pdf_processing")
def pdf_processing(data: PDFProcessingTrace):
    with client.start_as_current_observation(
        as_type="span",
        name="PDF Processing",
        input={
            "total_chunks": data.total_chunks
        }
    ) as trace:
        trace.update(
            output={
                "status": data.status
            },
            metadata={
                "processing_time_seconds": data.latency
            }
        )

    client.flush()
    return {"status": "success"}

@app.post("/traces/pdf_extracting")
def pdf_extraction(data:PDFExtractionTrace):
    with client.start_as_current_observation(
        as_type="span",
        name="PDF Extracting",
        input={
            "filename": data.filename
        }
    ) as trace:
        trace.update(
            output={
                "status": data.status
            },
            metadata={
                "extraction_time_seconds": data.latency
            }
        )

    client.flush()
    return {"status": "success"}

@app.post("/traces/faiss_search")
def faiss_search(data: FAISSSearchTrace):
    with client.start_as_current_observation(
        as_type="span",
        name="FAISS Search",
        input={
            "top_k": data.top_k
        }
    ) as trace:
        trace.update(
            output={
                "retrieved_count": data.retrieved_count,
                "distances": data.distances
            },
            metadata={
                "retrieval_time_seconds": data.latency
            }
        )

    client.flush()
    return {"status": "success"}

@app.post("/traces/relevance_evaluation")
def relevance_evaluation(data: RelevanceEvaluationTrace):
    with client.start_as_current_observation(
        as_type="span",
        name="Relevance Evaluation",
        input={
            "total_chunks": data.total_chunks
        }
    ) as trace:
        trace.update(
            output={
                "relevant_chunks": data.relevant_chunks,
                "irrelevant_chunks": data.irrelevant_chunks,
                "relevance_percentage": data.relevance_percentage
            },
            metadata={
                "evaluation_time_seconds": data.latency
            }
        )

    client.flush()
    return {"status": "success"}

@app.post("/trace/response")
def getresponse(data: ResponseGenerationTrace):
    with client.start_as_current_observation(
        as_type="generation",
        name="Response Generation",
        model=data.model,
        input={
            "question": data.question
        }
    ) as trace:
        trace.update(
            output={
                "answer": data.answer,
                "status": data.status
            },
            metadata={
                "generation_time_seconds": data.latency
            },
            usage_details={
                "input": data.input_tokens or 0,
                "output": data.output_tokens or 0,
                "total": data.total_tokens or 0
            }
        )

    client.flush()
    return {"status": "success"}

@app.post("/traces/answer_evaluation")
def answer_evaluation(data: AnswerEvaluationTrace):
    with client.start_as_current_observation(
        as_type="span",
        name="Answer Evaluation",
        input={
            "evaluation_type": "answer_correctness"
        }
    ) as trace:
        trace.update(
            output={
                "correctness_score": data.correctness_score
            },
            metadata={
                "evaluation_time_seconds": data.latency
            }
        )

    client.flush()
    return {"status": "success"}