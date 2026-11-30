FROM python:3.12-slim
WORKDIR /app
COPY index.html app.py ./
ENV PORT=8000
EXPOSE 8000
CMD ["python", "app.py"]
