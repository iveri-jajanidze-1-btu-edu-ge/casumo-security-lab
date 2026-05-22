import json
from datetime import datetime
from pathlib import Path

LAB_ROOT = Path.home() / "casumo-security-lab"
SCANS_DIR = LAB_ROOT / "scans"
REPORTS_DIR = LAB_ROOT / "reports"

SEVERITIES = ["ERROR", "WARNING", "INFO"]


def load_json(path):
    if not path.exists():
        return None

    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return None


def findings(data):
    if not data:
        return []
    return data.get("results", [])


def severity(finding):
    return finding.get("extra", {}).get("severity", "INFO")


def build_report():
    generated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    components = [
        ("vulnerable-api", SCANS_DIR / "semgrep-vulnerable-api.json"),
        ("fixed-api", SCANS_DIR / "semgrep-fixed-api.json"),
    ]

    lines = [
        "# Semgrep SAST Summary",
        "",
        f"Generated at: {generated_at}",
        "",
        "## Purpose",
        "",
        "This report summarises Semgrep SAST output for both API components.",
        "",
        "| Component | Scan file | ERROR | WARNING | INFO | Total |",
        "|---|---|---:|---:|---:|---:|",
    ]

    detailed = []

    for label, path in components:
        data = load_json(path)
        results = findings(data)
        counts = {item: 0 for item in SEVERITIES}

        for result in results:
            sev = severity(result)
            counts[sev if sev in counts else "INFO"] += 1

        total = sum(counts.values())
        lines.append(
            f"| {label} | {path.name} | {counts['ERROR']} | "
            f"{counts['WARNING']} | {counts['INFO']} | {total} |"
        )

        detailed.append((label, results))

    lines.extend(["", "## Detailed findings", ""])

    for label, results in detailed:
        lines.append(f"### {label}")
        lines.append("")

        if not results:
            lines.append("No findings reported.")
            lines.append("")
            continue

        for result in results:
            rule_id = result.get("check_id", "unknown")
            msg = result.get("extra", {}).get("message", "No message")
            path_str = result.get("path", "unknown")
            line = result.get("start", {}).get("line", "?")
            sev = severity(result)

            lines.extend(
                [
                    f"- **{sev}** `{rule_id}`",
                    f"  - File: `{path_str}` line {line}",
                    f"  - {msg}",
                    "",
                ]
            )

    lines.extend(
        [
            "## Interview note",
            "",
            "SAST findings require manual triage. The goal is to use Semgrep as one signal, not as a replacement for secure design, code review, threat modelling, or business logic testing.",
            "",
        ]
    )

    return "\n".join(lines)


def main():
    REPORTS_DIR.mkdir(exist_ok=True)
    report_path = REPORTS_DIR / "semgrep-summary.md"
    report_path.write_text(build_report(), encoding="utf-8")
    print(f"Semgrep summary generated: {report_path}")


if __name__ == "__main__":
    main()
