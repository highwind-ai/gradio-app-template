ARG BASE_IMAGE=python:3.12-slim
FROM --platform=linux/amd64 ${BASE_IMAGE}

# Set the working directory
WORKDIR /app

# Install the required packages
RUN pip install gradio

COPY requirements.txt ./
RUN python -m pip install --no-cache-dir -r requirements.txt

COPY app.py  ./

# Listen on all interfaces so App Runner / health checks can reach the app (default is 127.0.0.1)
ENV GRADIO_SERVER_NAME="0.0.0.0"
EXPOSE 7860

# Command to run the application
CMD ["gradio", "app.py"]
