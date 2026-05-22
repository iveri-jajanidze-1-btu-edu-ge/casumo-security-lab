import json
from datetime import datetime
from pathlib import Path

LAB_ROOT = Path(__file__).resolve().parents[1]
DATA_FILE = LAB_ROOT / "data" / "findings-data.json"
REPORTS_DIR = LAB_ROOT / "reports"


def load_findings():
    return json.loads(DATA_FILE.read_text(encoding="utf-8"))


def impact_score(value):
    return {"low": 0, "medium": 1, "high": 2}.get(value, 0)


def priority_score(finding):
    score = finding["cvss"]

    if finding["internet_facing"]:
        score += 2

    if finding["critical_asset"]:
        score += 2

    if finding["known_exploit"]:
        score += 3

    score += impact_score(finding["business_impact"])

    if finding["epss"] >= 0.5:
        score += 2
    elif finding["epss"] >= 0.1:
        score += 1

    return round(score, 2)


def yes_no(value):
    return "Yes" if value else "No"


def build_markdown_report(ranked_findings):
    generated_at = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    lines = [
        "# Prioritised Security Findings Report",
        "",
        f"Generated at: {generated_at}",
        "",
        "## Prioritisation approach",
        "",
        "This report uses CVSS as a technical severity baseline, but does not rely on CVSS alone.",
        "",
        "Additional prioritisation factors:",
        "",
        "- EPSS as an exploitation-likelihood signal",
        "- Internet exposure",
        "- Asset criticality",
        "- Business impact",
        "- Known exploit availability",
        "- Practical remediation urgency",
        "",
        "EPSS is useful, but it is not treated as a complete risk score because it does not know local architecture, compensating controls, asset criticality, or business context.",
        "",
        "## Summary table",
        "",
        "| Rank | ID | Finding | Severity | CVSS | EPSS | Internet-facing | Critical asset | Business impact | Priority score |",
        "|---:|---|---|---|---:|---:|---|---|---|---:|",
    ]

    for rank, finding in enumerate(ranked_findings, start=1):
        lines.append(
            f"| {rank} | {finding['id']} | {finding['title']} | "
            f"{finding['severity']} | {finding['cvss']} | {finding['epss']} | "
            f"{yes_no(finding['internet_facing'])} | "
            f"{yes_no(finding['critical_asset'])} | "
            f"{finding['business_impact']} | {priority_score(finding)} |"
        )

    lines.extend(["", "## Detailed findings", ""])

    for rank, finding in enumerate(ranked_findings, start=1):
        lines.extend(
            [
                f"### {rank}. {finding['id']} — {finding['title']}",
                "",
                f"**Severity:** {finding['severity']}",
                f"**Priority score:** {priority_score(finding)}",
                f"**CVSS:** {finding['cvss']}",
                f"**EPSS:** {finding['epss']}",
                f"**Internet-facing:** {yes_no(finding['internet_facing'])}",
                f"**Critical asset:** {yes_no(finding['critical_asset'])}",
                f"**Business impact:** {finding['business_impact']}",
                "",
                "**Summary**",
                "",
                finding["summary"],
                "",
                "**Recommended remediation**",
                "",
                finding["remediation"],
                "",
            ]
        )

    lines.extend(
        [
            "## Release decision guidance",
            "",
            "Recommended release-blocking issues in this lab:",
            "",
            "- JWT decoded but not verified",
            "- Broken object-level authorization / IDOR",
            "- Business logic abuse in withdrawal flow",
            "",
            "Recommended tracked-but-not-immediate-blocker issues:",
            "",
            "- Missing security headers, depending on application context",
            "- Missing audit logging, if compensating monitoring exists temporarily",
            "",
        ]
    )

    return "\n".join(lines)


def main():
    findings = load_findings()
    ranked = sorted(findings, key=priority_score, reverse=True)

    print("\nPrioritised Findings\n" + "-" * 60)

    for finding in ranked:
        print(
            f'{finding["id"]} | {finding["title"]} | '
            f"Priority Score: {priority_score(finding)} | "
            f'CVSS: {finding["cvss"]} | EPSS: {finding["epss"]}'
        )

    REPORTS_DIR.mkdir(exist_ok=True)
    report_path = REPORTS_DIR / "prioritised-findings.md"
    report_path.write_text(build_markdown_report(ranked), encoding="utf-8")

    print(f"\nMarkdown report generated: {report_path}")


if __name__ == "__main__":
    main()
