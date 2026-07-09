FROM python:3.13-slim

WORKDIR /app

RUN apt-get update && apt-get install -y tzdata

ENV TZ=Asia/Bangkok

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

CMD ["fastapi", "dev", "--host", "0.0.0.0", "--port", "8000"]
