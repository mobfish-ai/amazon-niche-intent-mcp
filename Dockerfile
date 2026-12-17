# prior-art: Glama deploy probe "cannot be deployed" fix (2026-12-17) — self-host image for the public word-face server.
FROM python:3.12-slim
WORKDIR /app
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY server.py ./
COPY data ./data
# data/public-l1.json ships as the evaluation sample; point INTENT_DATA_PATH at your own full export in production.
ENV INTENT_DATA_PATH=/app/data/public-l1.json
EXPOSE 8000
CMD ["python", "server.py"]
