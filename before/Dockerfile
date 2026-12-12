FROM python:3.13-slim
WORKDIR /app
COPY site/ /app/
USER root
CMD ["python","-m","http.server","8080","--directory","/app"]
