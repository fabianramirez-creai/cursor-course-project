# syntax=docker/dockerfile:1.4

ARG PYTHON_VERSION=3.11-alpine
ARG APP_HOME=/app

##############################
# Base image with shared env #
##############################
FROM python:${PYTHON_VERSION} AS base

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PYTHONFAULTHANDLER=1 \
    PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PIP_DEFAULT_TIMEOUT=100 \
    PATH="/opt/venv/bin:$PATH"

WORKDIR ${APP_HOME}

##############################
# Builder stage (deps layer) #
##############################
FROM base AS builder

RUN apk add --no-cache build-base libffi-dev

RUN python -m venv /opt/venv && /opt/venv/bin/pip install --upgrade pip wheel setuptools

COPY requirements.txt .

RUN --mount=type=cache,target=/root/.cache/pip \
    /opt/venv/bin/pip install --no-cache-dir -r requirements.txt

##############################
# Runtime base (shared code) #
##############################
FROM base AS runtime

RUN apk add --no-cache libffi && \
    addgroup -S app && adduser -S app -G app

COPY --from=builder /opt/venv /opt/venv

COPY --chown=app:app main.py .
COPY --chown=app:app src ./src

USER app

EXPOSE 8000

##############################
# Development image          #
##############################
FROM runtime AS development

ENV FASTAPI_ENV=development \
    PYTHONPATH=${APP_HOME}

CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]

##############################
# Production image           #
##############################
FROM runtime AS production

ENV FASTAPI_ENV=production \
    UVICORN_WORKERS=4

HEALTHCHECK --interval=30s --timeout=5s --start-period=30s --retries=3 \
    CMD python -c "import urllib.request, sys; \
try: \
    urllib.request.urlopen('http://127.0.0.1:8000/health', timeout=3); \
except Exception: \
    sys.exit(1)"

ENTRYPOINT ["uvicorn"]
CMD ["main:app", "--host", "0.0.0.0", "--port", "8000", "--workers", "4"]


