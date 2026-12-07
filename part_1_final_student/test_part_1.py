"""Part 1 test scaffold: suggested case counts; refer to the task contracts and practice."""

from copy import deepcopy
from task_a_badge_scans import duplicate_badges_scan, duplicate_badges_set
from task_b_service_routes import find_route
from task_c_support_ranking import rank_support
from assessment_data import SCANS, GRAPH, RESOURCES, PROFILE, WEIGHTS

TEST_TASK = "ALL"  # Select "A", "B", "C", or "ALL" for the work you are checking.


def test_a_empty_input():
    """Completed example: both approaches should report no duplicates."""
    records = []
    expected = []
    actual_scan = duplicate_badges_scan(records)
    actual_set = duplicate_badges_set(records)
    assert actual_scan == expected
    assert actual_set == expected


def test_a_reporting_and_preservation():
    """Check badge identity, first-repeat order and unchanged input."""
    # Suggested: 4-6 logical test cases; combine assertions as useful.
    records_before = deepcopy(SCANS)
    report_scan = duplicate_badges_scan(SCANS)
    report_set = duplicate_badges_set(SCANS)
    assert report_scan == ["R204", "R101", "R330"]
    assert report_set == ["R204", "R101", "R330"]
    assert SCANS == records_before

    identity_records = [
        {"badge_id": "A", "name": "Same Name"},
        {"badge_id": "B", "name": "Same Name"},
        {"badge_id": "A", "name": "Changed Name"},
        {"badge_id": "A", "name": "Changed Name"},
    ]
    assert duplicate_badges_scan(identity_records) == ["A"]
    assert duplicate_badges_set(identity_records) == ["A"]
    assert identity_records == [
        {"badge_id": "A", "name": "Same Name"},
        {"badge_id": "B", "name": "Same Name"},
        {"badge_id": "A", "name": "Changed Name"},
        {"badge_id": "A", "name": "Changed Name"},
    ]


def test_b_routes_and_closures():
    """Check a normal route, a reroute and an unreachable goal."""
    # Suggested: 3 logical test cases; combine assertions as useful.
    graph_before = deepcopy(GRAPH)
    assert find_route(GRAPH, "Welcome", "Pickup") == [
        "Welcome", "Reception", "Shortcut", "Pickup"
    ]
    assert find_route(GRAPH, "Welcome", "Pickup", ["Shortcut"]) == [
        "Welcome", "Reception", "Hall", "Storage", "Pickup"
    ]
    assert find_route(GRAPH, "Welcome", "Pickup", ["Shortcut", "Storage"]) is None
    assert find_route(GRAPH, "Welcome", "Annex") is None
    assert GRAPH == graph_before


def test_b_boundaries_and_preservation():
    """Check route boundaries and independent source preservation."""
    # Suggested: 4-5 logical test cases; combine assertions as useful.
    graph_before = deepcopy(GRAPH)
    assert find_route(GRAPH, "Welcome", "Welcome") == ["Welcome"]
    assert find_route(GRAPH, "Welcome", "Welcome", ["Welcome"]) is None
    assert find_route(GRAPH, "Welcome", "Pickup", ["Welcome"]) is None
    assert find_route(GRAPH, "Welcome", "Pickup", ["Pickup"]) is None
    assert GRAPH == graph_before


def test_c_rankings_and_scores():
    """Check late candidates, an independent denominator and the exact tie."""
    # Suggested: 4-5 logical test cases; combine assertions as useful.
    resources_before = deepcopy(RESOURCES)
    profile_before = deepcopy(PROFILE)
    weights_before = deepcopy(WEIGHTS)

    top_two = rank_support(RESOURCES, PROFILE, WEIGHTS, 2)
    assert [row["id"] for row in top_two] == ["H01", "H03"]
    assert RESOURCES == resources_before
    assert PROFILE == profile_before
    assert WEIGHTS == weights_before

    reversed_resources = list(reversed(RESOURCES))
    top_two_reversed = rank_support(reversed_resources, PROFILE, WEIGHTS, 2)
    assert [row["id"] for row in top_two_reversed] == ["H01", "H03"]
    assert RESOURCES == resources_before

    all_rows = rank_support(RESOURCES, PROFILE, WEIGHTS, len(RESOURCES))
    assert [row["id"] for row in all_rows] == [
        "H01", "H03", "H04", "H05", "H02", "H06"
    ]
    h04 = next(row for row in all_rows if row["id"] == "H04")
    h05 = next(row for row in all_rows if row["id"] == "H05")
    assert h04["score"] == 3 / 5
    assert h04["union_weight"] == 5
    assert h05["score"] == 4 / 8
    assert h05["union_weight"] == 8


def test_c_boundaries_and_preservation():
    """Check result limits, missing tags and unchanged source inputs."""
    # Suggested: 6-8 logical test cases; combine assertions as useful.
    resources_before = deepcopy(RESOURCES)
    profile_before = deepcopy(PROFILE)
    weights_before = deepcopy(WEIGHTS)

    assert rank_support(RESOURCES, PROFILE, WEIGHTS, 0) == []
    assert len(rank_support(RESOURCES, PROFILE, WEIGHTS, 100)) == len(RESOURCES)
    assert rank_support([], PROFILE, WEIGHTS, 2) == []

    custom = [
        {"id": "MISSING", "title": "Missing", "tags": None},
        {"id": "DUPLICATE", "title": "Duplicate", "tags": ["urgent", "urgent"]},
    ]
    ranking = rank_support(custom, PROFILE, WEIGHTS, 2)
    duplicate = next(row for row in ranking if row["id"] == "DUPLICATE")
    missing = next(row for row in ranking if row["id"] == "MISSING")
    assert duplicate["score"] == 3 / 4
    assert duplicate["union_weight"] == 4
    assert missing["score"] == 0.0
    assert missing["union_weight"] == 4

    zero_union = rank_support(
        [{"id": "ZERO", "title": "Zero", "tags": None}],
        set(),
        {},
        1,
    )
    assert zero_union[0]["score"] == 0.0
    assert zero_union[0]["union_weight"] == 0

    assert RESOURCES == resources_before
    assert PROFILE == profile_before
    assert WEIGHTS == weights_before


def main():
    """Run the selected task checks independently of unfinished task tests."""
    if TEST_TASK not in ("A", "B", "C", "ALL"):
        raise ValueError('TEST_TASK must be "A", "B", "C", or "ALL"')
    if TEST_TASK in ("A", "ALL"):
        test_a_empty_input()
        test_a_reporting_and_preservation()
    if TEST_TASK in ("B", "ALL"):
        test_b_routes_and_closures()
        test_b_boundaries_and_preservation()
    if TEST_TASK in ("C", "ALL"):
        test_c_rankings_and_scores()
        test_c_boundaries_and_preservation()
    print("Selected Part 1 checks passed:", TEST_TASK)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run tests without Python optimization (-O).")
    main()