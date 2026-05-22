import json
from datetime import datetime
from pathlib import Path

LAB_ROOT = Path(__file__).resolve().parents[1]
SCANS_DIR = LAB_ROOT / "scans"
REPORTS_DIR = LAB_ROOT / "reports"


def load_json(path):
    if not path.exists():
        return None

    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return None


def extract_metadata(audit_data):
    if not audit_data:
        return {
            "dependencies": "N/A",
            "total": "N/A",
            "critical": "N/A",
            "high": "N/A",
            "moderate": "N/A",
            "low": "N/A",
            "info": "N/A",
        }

    metadata = audit_data.get("metadata", {})
    vulnerabilities = metadata.get("vulnerabilities", {})

    return {
        "dependencies": metadata.get("dependencies", {}).get("total", "N/A"),
        "total": vulnerabilities.get("total", 0),
        "critical": vulnerabilities.get("critical", 0),
        "high": vulnerabilities.get("high", 0),
        "moderate": vulnerabilities.get("moderate", 0),
        "low": vulnerabilities.get("low", 0),
        "info": vulnerabilities.get("info", 0),
    }


def build_report():
    generated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    files = [
        ("vulnerable-api", SCANS_DIR / "vulnerable-npm-audit.json"),
        ("fixed-api", SCANS_DIR / "fixed-npm-audit.json"),
    ]

    lines = [
        "# SCA / Dependency Scan Summary",
        "",
        f"Generated at: {generated_at}",
        "",
        "## Purpose",
        "",
        "This report summarises npm audit output for the vulnerable and fixed API components.",
        "",
        "| Component | Scan file | Dependencies | Total vulns | Critical | High | Moderate | Low | Info |",
        "|---|---|---:|---:|---:|---:|---:|---:|---:|",
    ]

    for component, path in files:
        data = load_json(path)
        meta = extract_metadata(data)
        lines.append(
            f"| {component} | {path.name} | {meta['dependencies']} | "
            f"{meta['total']} | {meta['critical']} | {meta['high']} | "
            f"{meta['moderate']} | {meta['low']} | {meta['info']} |"
        )

    lines.extend(
        [
            "",
            "## How SCA should be used",
            "",
            "SCA findings should be prioritised using severity, exploitability, reachability, exposure, patch availability, asset criticality, and business impact.",
            "",
        ]
    )

    return "\n".join(lines)


def main():
    REPORTS_DIR.mkdir(exist_ok=True)
    report_path = REPORTS_DIR / "sca-summary.md"
    report_path.write_text(build_report(), encoding="utf-8")
    print(f"SCA summary generated: {report_path}")


if __name__ == "__main__":
    main()
