from pydantic import BaseModel

class PDFExtractionTrace(BaseModel):
    filename: str
    status: str
    latency: float

class PDFProcessingTrace(BaseModel):
    total_chunks: int
    status: str
    latency: float

class EmbeddingTrace(BaseModel):
    total_chunks: int
    embedding_dimensions: int
    latency: float

class QueryEmbeddingTrace(BaseModel):
    question: str
    embedding_dimensions: int
    latency: float

class FAISSSearchTrace(BaseModel):
    top_k: int
    retrieved_count: int
    distances: list[float]
    latency: float

class RelevanceEvaluationTrace(BaseModel):
    total_chunks: int
    relevant_chunks: int
    irrelevant_chunks: int
    relevance_percentage: float
    latency: float

class ResponseGenerationTrace(BaseModel):
    question: str
    answer: str
    model: str
    input_tokens: int | None = None
    output_tokens: int | None = None
    total_tokens: int | None = None
    latency: float
    status: str

class AnswerEvaluationTrace(BaseModel):
    correctness_score: float
    latency: float