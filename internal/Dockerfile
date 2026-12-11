FROM python:3.12-slim

WORKDIR /app

COPY server.py /app/server.py

USER 10001:10001

EXPOSE 9090

CMD ["python", "-u", "server.py"]
