#!/bin/bash
# Quick start script for LMVagueness

echo "🚀 Starting LMVagueness backend..."
cd "$(dirname "$0")"

# Install dependencies if needed
if ! python3 -c "import fastapi" 2>/dev/null; then
    echo "Installing dependencies..."
    pip3 install -r api/requirements.txt
fi

# Start the server
echo "Starting API server on http://localhost:8000"
echo "Press Ctrl+C to stop"
echo ""
cd api && python3 -m uvicorn main:app --reload


