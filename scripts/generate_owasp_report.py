import json
from collections import defaultdict
from datetime import datetime
from pathlib import Path

LAB_ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = LAB_ROOT / "data" / "findings-data.json"
REPORTS_DIR = LAB_ROOT / "reports"


def load_findings():
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))


def build_report(findings):
    generated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    by_web = defaultdict(list)
    by_api = defaultdict(list)

    for finding in findings:
        by_web[finding["owasp_web"]].append(finding)
        by_api[finding["owasp_api"]].append(finding)

    lines = [
        "# OWASP Mapping Report",
        "",
        f"Generated at: {generated_at}",
        "",
        "## Purpose",
        "",
        "This report maps lab findings to OWASP Web Top 10 2021 and OWASP API Security Top 10 2023 categories.",
        "",
        "Important note: not every real-world API issue maps cleanly to the Web Top 10. Excessive data exposure is better represented in the OWASP API Security taxonomy.",
        "",
        "## Finding mapping",
        "",
        "| ID | Finding | OWASP Web Top 10 2021 | OWASP API Security Top 10 2023 |",
        "|---|---|---|---|",
    ]

    for finding in findings:
        lines.append(
            f"| {finding['id']} | {finding['title']} | "
            f"{finding['owasp_web']} | {finding['owasp_api']} |"
        )

    lines.extend(
        [
            "",
            "## Web Top 10 grouping",
            "",
        ]
    )

    for category, items in by_web.items():
        lines.append(f"### {category}")
        for item in items:
            lines.append(f"- {item['id']} — {item['title']}")
        lines.append("")

    lines.extend(
        [
            "## API Security Top 10 grouping",
            "",
        ]
    )

    for category, items in by_api.items():
        lines.append(f"### {category}")
        for item in items:
            lines.append(f"- {item['id']} — {item['title']}")
        lines.append("")

    lines.extend(
        [
            "## Interview note",
            "",
            "OWASP Top 10 is a useful communication and awareness framework, but it should not be treated as a complete vulnerability taxonomy.",
            "For API findings, OWASP API Security Top 10 is often more precise than the general Web Top 10.",
            "",
        ]
    )

    return "\n".join(lines)


def main():
    findings = load_findings()
    REPORTS_DIR.mkdir(exist_ok=True)
    report_path = REPORTS_DIR / "owasp-top10-coverage.md"
    report_path.write_text(build_report(findings), encoding="utf-8")
    print(f"OWASP mapping report generated: {report_path}")


if __name__ == "__main__":
    main()
