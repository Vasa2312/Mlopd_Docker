# Start from the official Python 3.13.5 slim image.
# This image already includes Python and keeps the container smaller than the full variant.
FROM python:3.13.5-slim

# Set the working directory inside the container to /app.
# If /app does not exist yet, Docker creates it automatically.
WORKDIR /app

# Copy the Python dependency file into the container.
# This is done before copying the source code so dependency installation can be cached.
COPY docker/requirements.txt /app/requirements.txt

# Upgrade pip to a newer version, then install all dependencies from requirements.txt.
# --no-cache-dir avoids storing pip's download cache, which reduces image size.
RUN pip install --no-cache-dir torch torchvision --index-url https://download.pytorch.org/whl/cpu
RUN pip install --no-cache-dir fastapi uvicorn transformers accelerate bitsandbytes

# Copy the application source code into the container.
# This includes app.py from src/.
COPY src /app/src

# Document that the app listens on port 8000.
EXPOSE 8000

# Start the FastAPI app with Uvicorn.
# Assumes the FastAPI instance is named "app" inside src/app.py.
CMD ["uvicorn", "src.app:app", "--host", "0.0.0.0", "--port", "8000"]
