# --- Stage 1: build del frontend React/Vite ---
FROM node:20-alpine AS frontend
WORKDIR /fe
COPY frontend/package.json frontend/package-lock.json ./
RUN npm ci
COPY frontend/ ./
RUN npm run build

# --- Stage 2: backend FastAPI che serve anche il frontend ---
FROM python:3.13-slim
WORKDIR /app

COPY backend/requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY backend/ ./
# Frontend buildato servito come statico da FastAPI
COPY --from=frontend /fe/dist ./static
ENV FRONTEND_DIST=/app/static

EXPOSE 8000
# Railway inietta $PORT; in locale ricade su 8000
CMD ["sh", "-c", "uvicorn app.main:app --host 0.0.0.0 --port ${PORT:-8000}"]
