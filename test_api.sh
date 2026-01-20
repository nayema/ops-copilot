#!/bin/bash
# Quick test script for the /chat endpoint

echo "Testing POST /chat endpoint..."
echo ""

curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"user_message": "hello", "thread_id": null}' \
  -w "\n\nHTTP Status: %{http_code}\n" \
  -s | jq . 2>/dev/null || curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"user_message": "hello", "thread_id": null}' \
  -w "\n\nHTTP Status: %{http_code}\n" \
  -s
