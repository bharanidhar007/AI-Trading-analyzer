
FROM python:3.11-slim
WORKDIR /app
COPY requirements.txt /app/
RUN apt-get update && apt-get install -y build-essential libpq-dev     && pip install --upgrade pip     && pip install -r requirements.txt
COPY . /app/backend
WORKDIR /app/backend
ENV PYTHONUNBUFFERED=1
