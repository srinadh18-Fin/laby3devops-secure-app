FROM alpine:3.14
RUN apk add --no-cache openssl curl python3 py3-pip
WORKDIR /app
COPY app.py .
CMD ["python3", "app.py"]
