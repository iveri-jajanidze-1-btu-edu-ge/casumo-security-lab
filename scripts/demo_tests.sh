#!/bin/bash

set -e

echo
echo "1. Vulnerable API: IDOR / excessive data exposure"
echo "------------------------------------------------"
curl -s http://localhost:3000/api/users/1/profile | jq
curl -s http://localhost:3000/api/users/2/profile | jq

echo
echo "2. Vulnerable API: withdrawal logic abuse"
echo "-----------------------------------------"
curl -s -X POST http://localhost:3000/api/withdraw \
  -H "Content-Type: application/json" \
  -d '{"userId":1,"amount":-1000}' | jq

echo
echo "3. Fixed API: unauthenticated request is blocked"
echo "------------------------------------------------"
curl -s http://localhost:3001/api/me/profile | jq

echo
echo "4. Fixed API: authenticated user profile"
echo "----------------------------------------"

cd ~/casumo-security-lab/fixed-api

USER_TOKEN=$(node generate-token.js | awk '/User token:/{getline; getline; print}')
ADMIN_TOKEN=$(node generate-token.js | awk '/Admin token:/{getline; getline; print}')

curl -s -H "Authorization: Bearer $USER_TOKEN" \
  http://localhost:3001/api/me/profile | jq

echo
echo "5. Fixed API: normal user blocked from admin action"
echo "---------------------------------------------------"
curl -s -X POST http://localhost:3001/api/admin/update-balance \
  -H "Authorization: Bearer $USER_TOKEN" \
  -H "Content-Type: application/json" \
  -H "X-Correlation-ID: script-denied-admin-001" \
  -d '{"userId":1,"balance":500}' | jq

echo
echo "6. Fixed API: admin user allowed"
echo "--------------------------------"
curl -s -X POST http://localhost:3001/api/admin/update-balance \
  -H "Authorization: Bearer $ADMIN_TOKEN" \
  -H "Content-Type: application/json" \
  -H "X-Correlation-ID: script-admin-action-001" \
  -d '{"userId":1,"balance":500}' | jq

echo
echo "7. Fixed API: negative withdrawal blocked"
echo "-----------------------------------------"
curl -s -X POST http://localhost:3001/api/withdraw \
  -H "Authorization: Bearer $USER_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"amount":-1000}' | jq

echo
echo "8. Fixed API: overdraft / excessive withdrawal blocked"
echo "------------------------------------------------------"
curl -s -X POST http://localhost:3001/api/withdraw \
  -H "Authorization: Bearer $USER_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"amount":999999}' | jq
