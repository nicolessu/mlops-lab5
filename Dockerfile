FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

WORKDIR /app/src
RUN python train.py

EXPOSE 8501

CMD ["python", "main.py"]
