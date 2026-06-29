FROM python:3.12-slim

WORKDIR /app

# requirements.txtを先にコピー
COPY requirements.txt .

# ライブラリをインストール
RUN pip install --no-cache-dir -r requirements.txt

# ソースコードをコピー
COPY . .

CMD ["python", "main.py"]
