#!/usr/bin/env python3
"""
Sync Bugs Runner for Portal Pass Automation.
Connects Google Sheet (Portal_Pass_BUG_Report) with Playwright tests.

Workflow:
1. Reads 'Issue List' tab from Google Sheet.
2. Finds issues where Status == 'Fixed' and Automation == 'Enabled'.
3. Executes the corresponding Playwright test for that bug.
4. Updates the Sheet:
   - If PASS: Changes Status to 'Retest' (or specified), updates Comment with timestamp.
   - If FAIL: Keeps/updates Status to 'Open' (Regression), updates Comment with error.
"""

import argparse
import os
import re
import subprocess
import sys
from datetime import datetime
from pathlib import Path

# Spreadsheet configuration
SPREADSHEET_ID = "10naYj1a91Rxu0aWMYbFibNjzgvgsPb9n7B2tRay7_GM"
SHEET_TAB = "Issue List"

# Path to python virtualenv inside project
PROJECT_ROOT = Path(__file__).resolve().parent
VENV_PYTEST = PROJECT_ROOT / ".venv" / "bin" / "pytest"
if not VENV_PYTEST.exists():
    VENV_PYTEST = "pytest"

# Bug ID to Test mapping
# Map bug IDs to pytest expressions/files
BUG_TEST_MAP = {
    "BUG-001": {
        "title": "Login fails with valid credentials on Chrome",
        "test_target": "tests/test_admin_login.py",
        "filter": "test_valid_admin_login",
        "description": "Verifies valid login redirects to Admin Dashboard"
    },
    "BUG-009": {
        "title": "Forgot Password link opens wrong page in Safari",
        "test_target": "tests/test_admin_login.py",
        "filter": "test_admin_login_page_loads",
        "description": "Verifies Forgot Password button visibility and redirect"
    },
    "BUG-011": {
        "title": "Email and Password fields missing asterisk (*) symbol",
        "test_target": "tests/test_admin_login.py",
        "filter": "test_admin_login_page_loads",
        "description": "Verifies login form field structure and mandatory labels"
    }
}


def run_gsheets_cmd(args):
    """Run gsheets CLI command and return stdout."""
    cmd = ["gsheets"] + args
    res = subprocess.run(cmd, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"gsheets command failed: {res.stderr or res.stdout}")
    return res.stdout


def fetch_sheet_rows():
    """Fetch rows from Issue List sheet."""
    output = run_gsheets_cmd(["readonly", "read", SPREADSHEET_ID, f"'{SHEET_TAB}'!A4:R100"])
    lines = [line.split("\t") for line in output.strip().split("\n")]
    if not lines or len(lines) < 2:
        return [], []
    
    headers = [h.strip() for h in lines[0]]
    rows = lines[1:]
    return headers, rows


def find_eligible_bugs(headers, rows):
    """Find rows where Status == 'Fixed' and Automation == 'Enabled'."""
    try:
        bug_id_idx = headers.index("Bug ID")       # Col A
        title_idx = headers.index("Title")         # Col B
        status_idx = headers.index("Status")       # Col L
        comment_idx = headers.index("Comment")     # Col O
        auto_idx = headers.index("Automation")     # Col R
    except ValueError as e:
        raise ValueError(f"Missing required header column: {e}")

    eligible = []
    for row_offset, row in enumerate(rows):
        sheet_row_num = row_offset + 5  # Row 4 is header, so row index 0 is row 5
        if len(row) <= max(status_idx, auto_idx):
            continue
        
        bug_id = row[bug_id_idx].strip() if len(row) > bug_id_idx else ""
        title = row[title_idx].strip() if len(row) > title_idx else ""
        status = row[status_idx].strip() if len(row) > status_idx else ""
        automation = row[auto_idx].strip() if len(row) > auto_idx else ""
        comment = row[comment_idx].strip() if len(row) > comment_idx else ""

        if status.lower() == "fixed" and automation.lower() == "enabled":
            eligible.append({
                "row_num": sheet_row_num,
                "bug_id": bug_id,
                "title": title,
                "status": status,
                "automation": automation,
                "comment": comment
            })

    return eligible


def run_playwright_test(bug_id, browser="chromium"):
    """Execute the mapped Playwright test for a given bug ID."""
    if bug_id not in BUG_TEST_MAP:
        return False, f"No automated test mapped for {bug_id} in BUG_TEST_MAP"

    mapping = BUG_TEST_MAP[bug_id]
    test_target = mapping["test_target"]
    test_filter = mapping.get("filter", "")

    # Build pytest command
    cmd = [
        str(VENV_PYTEST),
        test_target,
    ]
    if test_filter:
        if browser != "all":
            cmd.extend(["-k", f"{test_filter} and {browser}"])
        else:
            cmd.extend(["-k", test_filter])

    print(f"\n[{bug_id}] Executing Playwright Test: {' '.join(cmd)}")
    result = subprocess.run(cmd, cwd=str(PROJECT_ROOT), capture_output=True, text=True)

    passed = (result.returncode == 0)
    output_snippet = (result.stdout + "\n" + result.stderr)[-500:].strip()
    return passed, output_snippet


def update_sheet_result(row_num, bug_id, passed, browser="chromium"):
    """Update Status (Col L) and Comment (Col O) in Google Sheet."""
    now_str = datetime.now().strftime("%d-%b-%Y %H:%M")
    if passed:
        new_status = "Retest"
        comment = f"Automation PASSED via Playwright ({browser}) on {now_str}. Ready for QA retest."
    else:
        new_status = "In Progress"
        comment = f"Automation FAILED via Playwright ({browser}) on {now_str}. Regression detected."

    print(f"Updating Sheet row {row_num} -> Status: {new_status}")
    run_gsheets_cmd(["mutate", "write", SPREADSHEET_ID, f"'{SHEET_TAB}'!L{row_num}", new_status])
    run_gsheets_cmd(["mutate", "write", SPREADSHEET_ID, f"'{SHEET_TAB}'!O{row_num}", comment])
    print(f"✓ Sheet updated successfully for {bug_id}!")


def main():
    parser = argparse.ArgumentParser(description="Sync Google Sheet Bug Tracker with Playwright Tests")
    parser.add_argument("--check", action="store_true", help="List eligible bugs without running tests")
    parser.add_argument("--run", action="store_true", help="Run tests for eligible bugs and update sheet")
    parser.add_argument("--bug", type=str, help="Run only for a specific Bug ID (e.g. BUG-001)")
    parser.add_argument("--browser", type=str, default="chromium", choices=["chromium", "firefox", "webkit", "all"],
                        help="Browser to run test in (default: chromium)")
    args = parser.parse_args()

    print("=" * 70)
    print("📋 Portal Pass - Bug Tracker & Playwright Automation Sync".center(70))
    print("=" * 70)

    print("\nFetching current bug statuses from Google Sheet...")
    headers, rows = fetch_sheet_rows()
    eligible = find_eligible_bugs(headers, rows)

    if not eligible:
        print("\nℹ️ No bugs currently have Status='Fixed' AND Automation='Enabled'.")
        print("   To run automation on an issue, set Status to 'Fixed' and Automation to 'Enabled' in the Sheet.")
        return

    print(f"\n🔍 Found {len(eligible)} bug(s) ready for automated verification:")
    for b in eligible:
        has_test = "✅ Mapped" if b["bug_id"] in BUG_TEST_MAP else "⚠️ No Test Mapped"
        print(f"  • Row {b['row_num']}: {b['bug_id']} - {b['title']} [{has_test}]")

    if args.check or (not args.run and not args.bug):
        print("\n💡 Run with '--run' to execute tests and update the Sheet, or '--bug BUG-XXX' for a specific bug.")
        return

    # Filter target bugs
    targets = eligible
    if args.bug:
        targets = [b for b in eligible if b["bug_id"].upper() == args.bug.upper()]
        if not targets:
            print(f"\n⚠️ Bug ID {args.bug} not found in eligible list (must be Status=Fixed & Automation=Enabled).")
            return

    for bug in targets:
        bug_id = bug["bug_id"]
        row_num = bug["row_num"]

        print(f"\n{'='*70}")
        print(f"▶ Processing {bug_id}: {bug['title']}")
        print(f"{'='*70}")

        passed, details = run_playwright_test(bug_id, browser=args.browser)
        if passed:
            print(f"✅ {bug_id} Test PASSED!")
            update_sheet_result(row_num, bug_id, passed=True, browser=args.browser)
        else:
            print(f"❌ {bug_id} Test FAILED or Not Found.")
            print(f"Details:\n{details}")
            # If user wants failures recorded
            update_sheet_result(row_num, bug_id, passed=False, browser=args.browser)

    print("\n🎉 All automation sync tasks completed!")


if __name__ == "__main__":
    main()
