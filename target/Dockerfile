FROM python:3.12-slim

RUN apt-get update && apt-get install -y \
    curl \
    iproute2 \
    iputils-ping \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /app

RUN pip install --no-cache-dir flask==3.1.2

COPY app.py /app/app.py

RUN mkdir -p /app/logs /app/data \
    && chown -R 10001:10001 /app

USER 10001:10001

EXPOSE 8080

CMD ["python", "-u", "app.py"]
