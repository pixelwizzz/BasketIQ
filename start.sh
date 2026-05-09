#!/bin/bash
# 1. Start FastAPI in the background
echo "Starting FastAPI backend..."
uvicorn app:app --host 0.0.0.0 --port 8000 &

# 2. Give the backend a few seconds to load the ML rules
sleep 3

# 3. Start Streamlit in the foreground on Hugging Face's required port (7860)
echo "Starting Streamlit frontend..."
streamlit run streamlit_app.py --server.port 7860 --server.address 0.0.0.0