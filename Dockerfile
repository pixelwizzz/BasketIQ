# Use a lightweight Python base image
FROM python:3.10-slim

# Set the working directory inside the container
WORKDIR /app

# Copy the requirements file first to leverage Docker layer caching
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of your project files into the container
COPY . .

# Make the startup script executable
RUN chmod +x start.sh

# Expose Streamlit's port for Hugging Face Spaces (FastAPI stays hidden securely inside the container)
EXPOSE 7860

# Command to run when the container starts
CMD ["./start.sh"]