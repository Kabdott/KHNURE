FROM python:3.13-slim

WORKDIR /lbCi

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY LB3.py .

RUN useradd --create-home appuser
USER appuser

EXPOSE 8000
CMD ["gunicorn", "--bind", "0.0.0.0:8000", "--workers", "2", "LB3:app"]
