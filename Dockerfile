FROM python:3.12-slim
WORKDIR /app
COPY server.py /app/server.py
COPY web /app/web
USER 65532:65532
ENV AGENTOS_HOST=0.0.0.0 PYTHONDONTWRITEBYTECODE=1
EXPOSE 8080
CMD ["python", "server.py"]
