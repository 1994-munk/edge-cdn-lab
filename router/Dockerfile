FROM python:3.12-alpine
WORKDIR /app
COPY router.py .
RUN pip install --no-cache-dir flask==3.0.3 requests==2.32.3
EXPOSE 80
CMD ["python", "router.py"]
