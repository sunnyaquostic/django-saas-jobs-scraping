FROM python:3.11-slim AS builder

WORKDIR /app

RUN pip install --no-cache-dir uv

RUN uv venv /opt/venv

ENV PATH="/opt/venv/bin:$PATH"

COPY pyproject.toml uv.lock ./

RUN uv pip install --no-cache-dir .

FROM python:3.11-slim

ENV PATH="/opt/venv/bin:$PATH"
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

COPY --from=builder /opt/venv /opt/venv
COPY . .

EXPOSE 8000
