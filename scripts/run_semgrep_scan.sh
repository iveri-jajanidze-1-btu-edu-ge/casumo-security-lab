#!/bin/bash

set -e

echo
echo "Running Semgrep SAST scan..."
echo "============================"

semgrep scan \
  --config "p/javascript" \
  --json \
  --output scans/semgrep-vulnerable-api.json \
  vulnerable-api/app.js || true

semgrep scan \
  --config "p/javascript" \
  --json \
  --output scans/semgrep-fixed-api.json \
  fixed-api/app.js || true

echo "Semgrep outputs:"
ls -la scans/semgrep-*.json
