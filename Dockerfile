FROM python:3.9-slim

WORKDIR /app

RUN pip install --no-cache-dir flask numpy tensorflow

COPY . .

EXPOSE 7860

CMD ["python", "app.py"]