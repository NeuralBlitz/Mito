FROM python:3.11-slim

WORKDIR /app

# 'full' preserves the existing inference image dependency behavior.
# 'api' is an explicitly selected, lightweight HTTP/auth smoke-test profile.
ARG MITO_DEPENDENCY_PROFILE=full
COPY requirements.txt requirements-api.txt ./
RUN set -eu; \
    case "${MITO_DEPENDENCY_PROFILE}" in \
      api) \
        python -m pip install --no-cache-dir -r requirements-api.txt \
        ;; \
      full) \
        apt-get update && apt-get install -y --no-install-recommends \
          curl git build-essential && \
        rm -rf /var/lib/apt/lists/* && \
        python -m pip install --no-cache-dir -r requirements.txt \
        ;; \
      *) \
        echo "MITO_DEPENDENCY_PROFILE must be 'api' or 'full'" >&2; exit 2 \
        ;; \
    esac

COPY . .

# This repository uses PYTHONPATH; no pyproject.toml/setup.py install exists.
ENV PYTHONPATH=/app
ENV MITO_HOME=/app

EXPOSE 8000

# No external curl package is needed to probe the public root status endpoint.
HEALTHCHECK --interval=30s --timeout=5s --start-period=15s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8000/', timeout=3).read()"

CMD ["python", "-m", "server.api"]
