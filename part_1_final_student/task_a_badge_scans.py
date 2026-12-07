"""Part 1 Task A: complete the two algorithm functions; presentation is supplied."""

from assessment_data import SCANS
from show_results import show_duplicates


def duplicate_badges_scan(records):
    """Return each repeated badge ID once, in first-repeat order."""
    reported = set()
    result = []
    for i, record in enumerate(records):
        badge_id = record["badge_id"]
        if badge_id in reported:
            continue
        for earlier_record in records[:i]:
            if earlier_record["badge_id"] == badge_id:
                reported.add(badge_id)
                result.append(badge_id)
                break
    return result


def duplicate_badges_set(records):
    """Return the same ordered duplicate report using set membership."""
    seen = set()
    reported = set()
    result = []
    for record in records:
        badge_id = record["badge_id"]
        if badge_id in seen and badge_id not in reported:
            reported.add(badge_id)
            result.append(badge_id)
        seen.add(badge_id)
    return result



def main():
    """Show the same useful duplicate report from both approaches."""
    show_duplicates("BADGE SCAN REVIEW - DIRECT COMPARISON", duplicate_badges_scan(SCANS))
    show_duplicates("\nBADGE SCAN REVIEW - SET-SUPPORTED", duplicate_badges_set(SCANS))
    print("An ID is reported once, when its first repeat is encountered.")
    print("Badge ID defines identity; the person's name does not.")


if __name__ == "__main__":
    main()
