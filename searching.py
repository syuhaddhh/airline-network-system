"""Searching algorithms for Lost in the Wild location records.

Required public interfaces:
- linear_search(records, key, target) -> list[dict]
- binary_search(sorted_records, key, target) -> list[dict]

Note: bisect and third-party search utilities are intentionally NOT used.
"""

from __future__ import annotations

from typing import Any


def _validate_records_and_key(records: list[dict[str, Any]], key: str) -> None:
    for rec in records:
        if not isinstance(rec, dict):
            raise TypeError("Each record must be a dict.")
        if key not in rec:
            raise KeyError(f"Key '{key}' not found in record.")


def linear_search_with_metrics(
    records: list[dict[str, Any]],
    key: str,
    target: Any,
) -> tuple[list[dict[str, Any]], int]:
    """Linear search returning (matches, comparisons)."""
    if not records:
        return [], 0

    _validate_records_and_key(records, key)
    matches: list[dict[str, Any]] = []
    comparisons = 0

    for rec in records:
        comparisons += 1
        if rec[key] == target:
            matches.append(dict(rec))

    return matches, comparisons


def linear_search(
    records: list[dict[str, Any]],
    key: str,
    target: Any,
) -> list[dict[str, Any]]:
    """Return all records matching target on key using Linear Search."""
    matches, _ = linear_search_with_metrics(records, key, target)
    return matches


def binary_search_with_metrics(
    sorted_records: list[dict[str, Any]],
    key: str,
    target: Any,
) -> tuple[list[dict[str, Any]], int]:
    """Binary search on ascending-sorted records returning (matches, comparisons).

    Assumes `sorted_records` is sorted in ascending order by `key`.
    Expands outward from any hit index to collect all exact duplicate matches.
    """
    if not sorted_records:
        return [], 0

    _validate_records_and_key(sorted_records, key)

    low = 0
    high = len(sorted_records) - 1
    found_idx = -1
    comparisons = 0

    while low <= high:
        mid = (low + high) // 2
        mid_val = sorted_records[mid][key]

        comparisons += 1
        if mid_val == target:
            found_idx = mid
            break

        comparisons += 1
        if mid_val < target:
            low = mid + 1
        else:
            high = mid - 1

    if found_idx == -1:
        return [], comparisons

    # Expand left for earlier duplicates
    left = found_idx - 1
    while left >= 0:
        comparisons += 1
        if sorted_records[left][key] == target:
            left -= 1
        else:
            break

    # Expand right for later duplicates
    right = found_idx + 1
    while right < len(sorted_records):
        comparisons += 1
        if sorted_records[right][key] == target:
            right += 1
        else:
            break

    matches = [dict(rec) for rec in sorted_records[left + 1 : right]]
    return matches, comparisons


def binary_search(
    sorted_records: list[dict[str, Any]],
    key: str,
    target: Any,
) -> list[dict[str, Any]]:
    """Return all records matching target on key using Binary Search.

    Requires `sorted_records` to be sorted in ascending order by `key`.
    """
    matches, _ = binary_search_with_metrics(sorted_records, key, target)
    return matches
