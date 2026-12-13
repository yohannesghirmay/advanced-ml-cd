FROM python:3.11-slim AS builder

WORKDIR /build

COPY requirements.txt .

RUN pip install --no-cache-dir --prefix=/install -r requirements.txt

COPY model/ ./model/

RUN python model/build_model.py


FROM python:3.11-slim AS runtime

WORKDIR /app

ENV PYTHONUNBUFFERED=1
ENV PORT=8000

RUN useradd --create-home --uid 10001 appuser

COPY --from=builder /install /usr/local

COPY app/ ./app/

COPY --from=builder /build/model/sentiment.onnx ./model/sentiment.onnx

USER appuser

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=5s --retries=3 \
 CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/health')"

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]