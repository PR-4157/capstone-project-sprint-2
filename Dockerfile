FROM python:3.13-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --upgrade pip
RUN pip install --upgrade wheel setuptools
RUN pip install -r requirements.txt

COPY . .

CMD ["python", "app.py"]
