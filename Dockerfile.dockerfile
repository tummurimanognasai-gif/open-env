FROM python:3.9-slim

WORKDIR /app

# Install dependencies
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy source code
COPY . .

# Environment variables for HF
ENV PYTHONUNBUFFERED=1
EXPOSE 7860

CMD ["python", "-m", "app.main"]