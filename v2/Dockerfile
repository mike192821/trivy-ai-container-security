FROM python:3.13-slim@sha256:168d3a5d10f2152f8e8d77b6843ac82c22a846cfefeef7afdf9aa630404e82a7
RUN apt-get update && apt-get install -y --only-upgrade libc-bin libc6 libssl3t64 libzstd1 openssl openssl-provider-legacy && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY site/ /app/
USER 10001:10001
HEALTHCHECK --interval=30s --timeout=5s --retries=3 CMD ["python", "-c", "import urllib.request; urllib.request.urlopen('http://127.0.0.1:8080/index.html', timeout=3).close()"]
CMD ["python","-m","http.server","8080","--directory","/app"]
