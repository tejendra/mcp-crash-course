FROM python:3.13.8-slim

WORKDIR /app

RUN pip install uv

COPY requirements.txt .

RUN uv venv
RUN uv pip install -r requirements.txt

COPY server.py .
COPY client-sse.py .

EXPOSE 8000

CMD ["uv", "run", "server.py"]