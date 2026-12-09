#!/usr/bin/env python3
"""
FHIR Validation Report Generator

Processes a FHIR Bundle of OperationOutcome resources and generates a markdown
report. Prints a condensed summary to the console and writes validation-report.md.
Exit code 1 if any error/fatal issues are found.
"""

import json
import sys
from datetime import datetime, timezone


def load_bundle(file_path):
    """Load and parse the FHIR Bundle from JSON file."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: File {file_path} not found")
        return None
    except json.JSONDecodeError as e:
        print(f"Error: Invalid JSON in {file_path}: {e}")
        return None


def extract_issues_from_bundle(bundle):
    """Extract all issues from OperationOutcome resources in the bundle."""
    issues = []

    if not bundle or bundle.get('resourceType') != 'Bundle':
        print("Error: Invalid or missing Bundle resource")
        return issues

    for entry in bundle.get('entry', []):
        resource = entry.get('resource', {})
        if resource.get('resourceType') != 'OperationOutcome':
            continue
        # Firely Terminal puts the message in details.text, the path in expression
        # and the file in an extension on the OperationOutcome
        file = next((e.get('valueString') for e in resource.get('extension', [])
                     if e.get('url', '').endswith('/operationoutcome-file')), None)
        for issue in resource.get('issue', []):
            issue.setdefault('diagnostics', issue.get('details', {}).get('text', 'No details provided'))
            if not issue.get('location'):
                issue['location'] = issue.get('expression', [])
            if file:
                issue['location'] = [f"{file}: {l}" for l in issue['location']] or [file]
            issues.append(issue)

    return issues


def categorize_issues(issues):
    """Categorize issues by severity."""
    categorized = {'fatal': [], 'error': [], 'warning': [], 'information': []}

    for issue in issues:
        severity = issue.get('severity', 'information').lower()
        categorized.get(severity, categorized['information']).append(issue)

    return categorized


def format_issue_for_table(issue):
    """Format a single issue for table display."""
    severity = issue.get('severity', 'information').lower()
    code = issue.get('code', 'unknown')
    diagnostics = issue.get('diagnostics', 'No details provided')
    location = issue.get('location', [])

    details = issue.get('details', {})
    coding = details.get('coding', [])
    detail_code = coding[0].get('code', '') if coding else ''

    location_str = location[0] if location else 'unknown location'
    message = diagnostics[:80] + "..." if len(diagnostics) > 80 else diagnostics
    display_code = detail_code if detail_code and detail_code != code else code

    return {
        'severity': severity.upper(),
        'code': display_code,
        'message': message,
        'location': location_str,
    }


def generate_summary_stats(categorized_issues):
    """Generate summary statistics."""
    stats = {severity: len(issues) for severity, issues in categorized_issues.items()}
    stats['total'] = sum(stats.values())
    return stats


def generate_markdown_report(bundle):
    """Generate the complete markdown report."""
    issues = extract_issues_from_bundle(bundle)

    if not issues:
        return "# FHIR Validation Report\n\nNo validation issues found. All resources are valid.\n"

    categorized = categorize_issues(issues)
    stats = generate_summary_stats(categorized)
    severities = ['fatal', 'error', 'warning', 'information']

    timestamp = datetime.now(timezone.utc).strftime('%Y-%m-%d %H:%M:%S UTC')

    markdown = "# FHIR Validation Report\n\n"
    markdown += f"**Generated:** {timestamp}\n\n"

    markdown += "## Summary\n\n"
    markdown += f"**Total Issues:** {stats['total']}\n\n"
    markdown += "| Severity | Count |\n"
    markdown += "|----------|-------|\n"
    for severity in severities:
        if stats[severity] > 0:
            markdown += f"| {severity.title()} | {stats[severity]} |\n"
    markdown += "\n"

    markdown += "## Issues\n\n"
    markdown += "| Severity | Code | Message | Location |\n"
    markdown += "|----------|------|---------|----------|\n"
    for severity in severities:
        for issue in categorized[severity]:
            f = format_issue_for_table(issue)
            markdown += f"| {f['severity']} | `{f['code']}` | {f['message']} | `{f['location']}` |\n"
    markdown += "\n"

    markdown += "<details>\n<summary>View detailed messages</summary>\n\n"
    issue_number = 1
    for severity in severities:
        if not categorized[severity]:
            continue
        markdown += f"### {severity.title()} Issues\n\n"
        for issue in categorized[severity]:
            code = issue.get('code', 'unknown')
            diagnostics = issue.get('diagnostics', 'No details provided')
            location = issue.get('location', [])
            coding = issue.get('details', {}).get('coding', [])
            detail_code = coding[0].get('code', '') if coding else ''
            system = coding[0].get('system', '') if coding else ''

            markdown += f"**Issue #{issue_number}**\n"
            markdown += f"- **Code:** `{code}`\n"
            if detail_code and detail_code != code:
                markdown += f"- **Detail Code:** `{detail_code}`\n"
            if system:
                markdown += f"- **System:** `{system}`\n"
            markdown += f"- **Message:** {diagnostics}\n"
            if location:
                markdown += f"- **Location:** {', '.join(location)}\n"
            markdown += "\n"
            issue_number += 1
    markdown += "</details>\n\n"

    return markdown


def main():
    if len(sys.argv) != 2:
        print("Usage: python generate_validation_report.py <bundle-file>")
        sys.exit(1)

    bundle_file = sys.argv[1]
    print(f"Processing FHIR Bundle: {bundle_file}")

    bundle = load_bundle(bundle_file)
    if not bundle:
        sys.exit(1)

    markdown_report = generate_markdown_report(bundle)

    output_file = "validation-report.md"
    try:
        with open(output_file, 'w', encoding='utf-8') as f:
            f.write(markdown_report)
        print(f"Report saved to: {output_file}")
    except Exception as e:
        print(f"Error writing report file: {e}")
        sys.exit(1)

    issues = extract_issues_from_bundle(bundle)
    categorized = categorize_issues(issues)
    stats = generate_summary_stats(categorized)

    print("\nValidation Summary:")
    print(f"   Total Issues: {stats['total']}")
    for severity in ['fatal', 'error', 'warning', 'information']:
        if stats[severity] > 0:
            print(f"   {severity.title()}: {stats[severity]}")

    if stats['total'] > 0:
        print(f"\n{'Severity':<8} {'Code':<40} {'Message':<50}")
        print(f"{'-'*8} {'-'*40} {'-'*50}")
        for severity in ['fatal', 'error', 'warning', 'information']:
            for issue in categorized[severity]:
                f = format_issue_for_table(issue)
                code = f['code'][:38] + ".." if len(f['code']) > 40 else f['code']
                message = f['message'][:48] + ".." if len(f['message']) > 50 else f['message']
                print(f"{f['severity']:<8} {code:<40} {message:<50}")

    if stats['fatal'] > 0 or stats['error'] > 0:
        print(f"\nValidation failed with {stats['fatal'] + stats['error']} critical issues")
        sys.exit(1)
    elif stats['warning'] > 0:
        print(f"\nValidation completed with {stats['warning']} warnings")
    else:
        print("\nValidation completed successfully!")


if __name__ == "__main__":
    main()
