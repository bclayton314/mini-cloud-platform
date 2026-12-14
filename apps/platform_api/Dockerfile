
# syntax=docker/dockerfile:1

ARG PYTHON_VERSION=3.14

FROM python:${PYTHON_VERSION}-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1

WORKDIR /app

RUN groupadd --gid 10001 appgroup \
    && useradd \
        --uid 10001 \
        --gid appgroup \
        --no-create-home \
        --shell /usr/sbin/nologin \
        appuser

COPY apps/platform_api/requirements.txt /tmp/requirements.txt

RUN python -m pip install \
        --no-cache-dir \
        -r /tmp/requirements.txt \
    && python -m pip check \
    && rm /tmp/requirements.txt

COPY apps/ /app/apps/
COPY scripts/validate_config.py /app/scripts/validate_config.py
COPY .env.example /app/.env.example

USER 10001:10001

EXPOSE 8000

HEALTHCHECK --interval=30s \
    --timeout=3s \
    --start-period=10s \
    --retries=3 \
    CMD ["python", "-c", "import os, urllib.request; urllib.request.urlopen('http://127.0.0.1:' + os.environ.get('APP_PORT', '8000') + '/live', timeout=2).close()"]

CMD ["python", "-m", "apps.platform_api.run", "--host", "0.0.0.0"]
