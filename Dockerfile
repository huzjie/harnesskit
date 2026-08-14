# ---- build the web console ----
FROM node:20-alpine AS web
WORKDIR /web
COPY web/package.json web/package-lock.json* ./
RUN npm install 2>/dev/null || npm install --legacy-peer-deps
COPY web/ ./
RUN npm run build

# ---- runtime ----
FROM python:3.12-slim
ENV PYTHONUNBUFFERED=1 \
    PIP_NO_CACHE_DIR=1 \
    HK_LOG_LEVEL=INFO

WORKDIR /app

COPY pyproject.toml README.md ./
COPY harnesskit/ ./harnesskit/
RUN pip install --no-cache-dir -e ".[full]"

COPY --from=web /web/dist ./web/dist

EXPOSE 8000
HEALTHCHECK --interval=30s --timeout=5s --retries=3 \
  CMD python -c "import urllib.request;urllib.request.urlopen('http://localhost:8000/healthz')" || exit 1

CMD ["harnesskit", "serve", "--host", "0.0.0.0", "--port", "8000"]
