#!/bin/bash
cd backend
uvicorn api.main:app --reload --port 8000