# 1. Usar imagen de Python (esta bien la que elegiste)
FROM python:3.12-slim

# 2. Directorio de trabajo
WORKDIR /app

# 3. Evitar archivos basura de Python
ENV PYTHONDONTWRITEBYTECODE = 1
ENV PYTHONUNBUFFERED = 1

# 4. Copiar requirements primero (esto hace que Docker sea más rápido)
COPY requirements.txt .

# 5. INSTALAR con pip (en lugar de npm)
RUN pip install --no-cache-dir --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt [cite: 50, 51]

# 6. Copiar el resto del código
COPY . .

# 7. Exponer el puerto
EXPOSE 8080

# 8. Comando para ejecutar FastAPI (en lugar de npm run dev)
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8080"]