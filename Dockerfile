FROM python:3.9-slim

WORKDIR /app

RUN pip install --no-cache-dir flask numpy tensorflow

COPY . .

EXPOSE 7860
ENV FLASK_APP=app.py
ENV FLASK_RUN_HOST=0.0.0.0
ENV FLASK_RUN_PORT=7860

CMD ["flask", "run", "--host=0.0.0.0", "--port=7860"]