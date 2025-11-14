# Dockerfile for secure algorithm testing
FROM python:3.11-slim
WORKDIR /app
COPY . /app
RUN pip install --no-cache-dir -r requirements.txt
CMD ["pytest", "--json-report", "--json-report-file=results.json"]
