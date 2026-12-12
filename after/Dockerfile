FROM python:3.13-slim
WORKDIR /app
COPY site/ /app/
USER 10001:10001
CMD ["python","-m","http.server","8080","--directory","/app"]
