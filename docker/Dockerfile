FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copy pyproject.toml and project metadata
COPY pyproject.toml README.md ./

# Copy source code and configs
COPY src/ ./src/
COPY configs/ ./configs/
COPY data/ ./data/

# Install python package
RUN pip install --no-cache-dir -e .

EXPOSE 8000

HEALTHCHECK --interval=30s --timeout=5s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8000/health || exit 1

CMD ["uvicorn", "patient_finding_agent.main:app", "--host", "0.0.0.0", "--port", "8000"]
