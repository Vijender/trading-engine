#!/bin/bash

echo "Starting FastAPI backend..."
(uvicorn backend.api.main:app --reload) &

echo "Starting Next.js UI..."
(cd ui && npm run dev) &