#!/bin/bash

# Qwen Agent - Single Start Script
# Runs both backend (FastAPI) and frontend (Next.js) concurrently

set -e

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$SCRIPT_DIR"

# Colors
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${BLUE}          Qwen Agent - Starting Services${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"

# Check if Ollama is running
echo -e "\n${YELLOW}Checking Ollama...${NC}"
if ! curl -s http://localhost:11434/api/tags > /dev/null 2>&1; then
    echo -e "${RED}Ollama is not running. Please start Ollama first:${NC}"
    echo -e "  ${GREEN}ollama serve${NC}"
    echo -e "\nThen pull the model if not already done:"
    echo -e "  ${GREEN}ollama pull qwen2.5:32b${NC}"
    exit 1
fi
echo -e "${GREEN}✓ Ollama is running${NC}"

# Check if model exists
if ! ollama list 2>/dev/null | grep -q "qwen2.5:32b"; then
    echo -e "${YELLOW}Model qwen2.5:32b not found. Pulling...${NC}"
    ollama pull qwen2.5:32b
fi
echo -e "${GREEN}✓ Model qwen2.5:32b available${NC}"

# Activate virtual environment
echo -e "\n${YELLOW}Activating Python environment...${NC}"
source venv/bin/activate
echo -e "${GREEN}✓ Python environment activated${NC}"

# Function to cleanup on exit
cleanup() {
    echo -e "\n${YELLOW}Shutting down services...${NC}"
    kill $BACKEND_PID 2>/dev/null || true
    kill $FRONTEND_PID 2>/dev/null || true
    echo -e "${GREEN}✓ Services stopped${NC}"
    exit 0
}

trap cleanup SIGINT SIGTERM

# Start backend
echo -e "\n${YELLOW}Starting backend (FastAPI)...${NC}"
python main.py &
BACKEND_PID=$!
sleep 2

# Check if backend started
if ! curl -s http://localhost:8000/health > /dev/null 2>&1; then
    echo -e "${RED}Backend failed to start${NC}"
    exit 1
fi
echo -e "${GREEN}✓ Backend running at http://localhost:8000${NC}"

# Start frontend
echo -e "\n${YELLOW}Starting frontend (Next.js)...${NC}"
cd dashboard
npm run dev &
FRONTEND_PID=$!
cd ..

sleep 3

echo -e "\n${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e "${GREEN}          All Services Running!${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"
echo -e ""
echo -e "  ${GREEN}Frontend:${NC}  http://localhost:3000"
echo -e "  ${GREEN}Backend:${NC}   http://localhost:8000"
echo -e "  ${GREEN}API Docs:${NC}  http://localhost:8000/docs"
echo -e ""
echo -e "${YELLOW}Press Ctrl+C to stop all services${NC}"
echo -e "${BLUE}━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━${NC}"

# Wait for processes
wait
