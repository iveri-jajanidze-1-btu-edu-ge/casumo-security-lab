#!/bin/bash

set -e

echo
echo "Running detect-secrets scan..."
echo "=============================="

detect-secrets scan \
  --exclude-files '(^|/)(node_modules|package-lock\.json|reports|scans|\.git|__pycache__|\.pytest_cache)/' \
  > scans/detect-secrets-baseline.json || true

echo "Secrets scan output: scans/detect-secrets-baseline.json"
