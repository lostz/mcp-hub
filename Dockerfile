FROM ghcr.io/astral-sh/uv:debian
WORKDIR /app
COPY . /app/
RUN  uv sync
CMD uv run uvicorn main:app --host 0.0.0.0 --port 8000 --log-level info
