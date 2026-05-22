#!/bin/bash

set -e

echo
echo "Checking API readiness..."
echo "========================="
python3 scripts/wait_for_apis.py

echo
echo "Checking Python formatting with black..."
echo "========================================"
black --check scripts tests

echo
echo "Running pytest security regression tests..."
echo "=========================================="
pytest --junitxml=reports/pytest-results.xml

echo
echo "Running demo API tests..."
echo "========================="
./scripts/demo_tests.sh

echo
echo "Running Semgrep static checks..."
echo "================================"
./scripts/run_semgrep_scan.sh

echo
echo "Running secrets scan..."
echo "======================="
./scripts/run_secrets_scan.sh

echo
echo "Running npm audit scans..."
echo "=========================="
cd vulnerable-api
npm audit --json > ../scans/vulnerable-npm-audit.json || true
cd ../fixed-api
npm audit --json > ../scans/fixed-npm-audit.json || true
cd ..

echo
echo "Generating Semgrep summary..."
echo "============================="
python3 scripts/generate_semgrep_summary.py

echo
echo "Generating OWASP mapping report..."
echo "=================================="
python3 scripts/generate_owasp_report.py

echo
echo "Generating prioritised findings report..."
echo "=========================================="
python3 scripts/prioritize_findings.py

echo
echo "Generating SCA summary..."
echo "========================="
python3 scripts/generate_sca_summary.py

echo
echo "Lab run completed successfully."
echo "Generated reports:"
echo "------------------"
ls -la reports
