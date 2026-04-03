FROM python:3.11-slim
WORKDIR /app
COPY . .
RUN pip install --no-cache-dir "openenv-core[core]>=0.2.1" fastapi uvicorn pydantic numpy
ENV PYTHONPATH=/app:/app/server
CMD ["uvicorn", "server.app:app", "--host", "0.0.0.0", "--port", "7860"]