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
RUN pip install --no-cache-dir gradio requests

# Copy the application source code into the container.
# This includes app.py from src/.
COPY src /app/src

# Document that the application listens on port 7860 inside the container.
# This does not publish the port by itself; docker run -p does that.
EXPOSE 7860

# Tell Gradio to listen on all network interfaces inside the container.
ENV GRADIO_SERVER_NAME=0.0.0.0

# Tell Gradio to use port 7860 inside the container.
ENV GRADIO_SERVER_PORT=7860

# Define the default command that runs when the container starts.
# This launches the Gradio app in src/app.py.
CMD ["python", "src/app.py"]