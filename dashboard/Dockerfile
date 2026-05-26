FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY app.py .
COPY dr-metrics.json .
COPY failover.sh .

RUN chmod +x failover.sh

CMD ["python", "app.py"]