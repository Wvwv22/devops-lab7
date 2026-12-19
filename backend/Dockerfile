FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    PDM_CHECK_UPDATE=false

WORKDIR /app

RUN python -m pip install --no-cache-dir pdm

COPY pyproject.toml pdm.lock README.md ./
COPY src ./src
RUN pdm install --prod

EXPOSE 8080
CMD ["pdm", "run", "python", "-m", "user_backend"]
