
import re
from pathlib import Path

import numpy as np
import onnxruntime as ort

from fastapi import FastAPI, HTTPException
from fastapi.concurrency import run_in_threadpool
from pydantic import BaseModel, Field, field_validator

app = FastAPI(title="ONNX Sentiment Analysis API")

MODEL_PATH = Path(__file__).parent.parent / "model" / "sentiment.onnx"

POSITIVE_WORDS = {
    "good", "great", "excellent", "amazing",
    "love", "happy", "wonderful", "best"
}

NEGATIVE_WORDS = {
    "bad", "terrible", "awful", "hate",
    "sad", "poor", "worst", "horrible"
}

session = None


def get_session():
    global session

    if session is None:
        if not MODEL_PATH.exists():
            raise RuntimeError("ONNX model not found")

        options = ort.SessionOptions()
        options.intra_op_num_threads = 1

        session = ort.InferenceSession(
            str(MODEL_PATH),
            sess_options=options,
            providers=["CPUExecutionProvider"]
        )

    return session


class SentimentRequest(BaseModel):
    text: str = Field(min_length=1, max_length=2000)

    @field_validator("text")
    @classmethod
    def validate_text(cls, value):
        value = value.strip()

        if not value:
            raise ValueError("Text cannot be empty")

        if any(ord(c) < 32 and c not in "\n\t\r" for c in value):
            raise ValueError("Unsupported control character")

        return value


class SentimentResponse(BaseModel):
    sentiment: str
    confidence: float
    positive_score: float
    negative_score: float


def extract_features(text):

    words = re.findall(r"[a-z']+", text.lower())

    positive = sum(
        word in POSITIVE_WORDS for word in words
    )

    negative = sum(
        word in NEGATIVE_WORDS for word in words
    )

    return np.array(
        [[positive, negative]],
        dtype=np.float32
    )


def predict_sentiment(text):

    model = get_session()

    features = extract_features(text)

    outputs = model.run(
        ["logits"],
        {"features": features}
    )[0][0]

    probabilities = np.exp(
        outputs - np.max(outputs)
    )

    probabilities /= probabilities.sum()

    index = int(np.argmax(probabilities))

    return SentimentResponse(
        sentiment="positive" if index == 0 else "negative",
        confidence=float(probabilities[index]),
        positive_score=float(probabilities[0]),
        negative_score=float(probabilities[1])
    )


@app.get("/")
async def home():
    return {
        "message": "Sentiment Analysis API is running"
    }


@app.get("/health")
async def health():
    try:
        get_session()
        return {"status": "healthy"}
    except RuntimeError as exc:
        raise HTTPException(status_code=503, detail=str(exc))


@app.post("/predict", response_model=SentimentResponse)
async def predict(request: SentimentRequest):

    try:
        return await run_in_threadpool(
            predict_sentiment,
            request.text
        )

    except RuntimeError as exc:
        raise HTTPException(status_code=503, detail=str(exc))
