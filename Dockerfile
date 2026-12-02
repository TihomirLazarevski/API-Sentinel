FROM python:3.13-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY sentinel sentinel
COPY examples examples
USER 65534
ENTRYPOINT ["python", "-m", "sentinel"]
