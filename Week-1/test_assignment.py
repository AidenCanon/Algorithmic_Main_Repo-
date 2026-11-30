"""Optional test support; students supply their focused cases and expectations."""

from contextlib import redirect_stdout
from io import StringIO

from Main import check_policy, main as run_reports, select_open_tickets
from ticket_data import TICKETS


def check_selection(selector, records, expected_ids, expected_issue_count):
    """Compare selected IDs and issue count with independently chosen expectations."""
    selected, issues = selector(records)
    assert [record["id"] for record in selected] == expected_ids
    assert len(issues) == expected_issue_count
    assert all(isinstance(issue, str) and issue.strip() for issue in issues)


def assignment_checks():
    """Check ticket selection, follow-up policies, and distinct report names."""
    open_tickets, issues = select_open_tickets(TICKETS)
    assert [ticket["id"] for ticket in open_tickets] == [
        "T01", "T02", "T03", "T04", "T06", "T07", "T09"
    ]
    assert len(issues) == 3

    follow_up, previous_selection = check_policy(open_tickets)
    assert [ticket["id"] for ticket in previous_selection] == [
        "T02", "T03", "T04", "T07", "T09"
    ]
    assert [ticket["id"] for ticket in follow_up] == ["T02", "T04", "T09"]

    output = StringIO()
    with redirect_stdout(output):
        run_reports()
    report_titles = [
        line for line in output.getvalue().splitlines()
        if line in {"Previous Follow-up Selection", "Follow-up Tickets"}
    ]
    assert report_titles == ["Previous Follow-up Selection", "Follow-up Tickets"]


def main():
    """Run real checks without allowing unfinished or disabled tests to pass."""
    if not __debug__:
        raise RuntimeError("Run tests without Python optimization (-O).")
    assignment_checks()
    print("Assignment checks passed.")


if __name__ == "__main__":
    main()