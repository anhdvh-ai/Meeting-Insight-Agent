FROM python:3.11-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy agent files
COPY CLAUDE.md .
COPY agent.py .

# Set stdin as interactive (needed for Rich prompts)
ENV PYTHONUNBUFFERED=1

ENTRYPOINT ["python", "agent.py"]
