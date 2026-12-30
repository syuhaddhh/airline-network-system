"""Sorting algorithms for Lost in the Wild location records.

Required public interfaces:
- insertion_sort(records, key, descending=False) -> list[dict]
- merge_sort(records, key, descending=False) -> list[dict]
- sort_records(records, key, algorithm, descending=False) -> list[dict]

Note: Built-in sorted() and list.sort() are intentionally NOT used.
"""

from __future__ import annotations

from typing import Any


def _extract_key(record: dict[str, Any], key: str) -> Any:
    """Extract and validate a record key."""
    if not isinstance(record, dict):
        raise TypeError("Each record must be a dict.")
    if key not in record:
        raise KeyError(f"Key '{key}' not found in record.")
    return record[key]


def _is_before(a_val: Any, b_val: Any, descending: bool) -> bool:
    """Return True if a_val should come before b_val for strict ordering.

    Strict comparison preserves stability when a_val == b_val.
    """
    if descending:
        return a_val > b_val
    return a_val < b_val


def insertion_sort_with_metrics(
    records: list[dict[str, Any]],
    key: str,
    descending: bool = False,
) -> tuple[list[dict[str, Any]], dict[str, int]]:
    """Insertion sort returning (sorted_copy, metrics)."""
    if not records:
        return [], {"comparisons": 0, "shifts": 0}

    # Validate keys upfront so empty/invalid inputs behave predictably
    for rec in records:
        _extract_key(rec, key)

    arr = [dict(rec) for rec in records]
    comparisons = 0
    shifts = 0

    for i in range(1, len(arr)):
        current = arr[i]
        current_key = current[key]
        j = i - 1

        while j >= 0:
            comparisons += 1
            if _is_before(current_key, arr[j][key], descending):
                arr[j + 1] = arr[j]
                shifts += 1
                j -= 1
            else:
                break

        arr[j + 1] = current

    return arr, {"comparisons": comparisons, "shifts": shifts}


def insertion_sort(
    records: list[dict[str, Any]],
    key: str,
    descending: bool = False,
) -> list[dict[str, Any]]:
    """Sort location records using Insertion Sort without mutating input."""
    sorted_records, _ = insertion_sort_with_metrics(records, key, descending=descending)
    return sorted_records


def merge_sort_with_metrics(
    records: list[dict[str, Any]],
    key: str,
    descending: bool = False,
) -> tuple[list[dict[str, Any]], dict[str, int]]:
    """Merge sort returning (sorted_copy, metrics)."""
    if not records:
        return [], {"comparisons": 0, "merges": 0}

    for rec in records:
        _extract_key(rec, key)

    metrics = {"comparisons": 0, "merges": 0}
    copied = [dict(rec) for rec in records]

    def _merge_sort(items: list[dict[str, Any]]) -> list[dict[str, Any]]:
        n = len(items)
        if n <= 1:
            return items

        mid = n // 2
        left = _merge_sort(items[:mid])
        right = _merge_sort(items[mid:])
        return _merge(left, right)

    def _merge(
        left: list[dict[str, Any]],
        right: list[dict[str, Any]],
    ) -> list[dict[str, Any]]:
        merged: list[dict[str, Any]] = []
        i = 0
        j = 0
        metrics["merges"] += 1

        while i < len(left) and j < len(right):
            metrics["comparisons"] += 1
            left_val = left[i][key]
            right_val = right[j][key]

            # Use <= (or >= for descending) so ties take from left -> stable sort
            take_left = (left_val >= right_val) if descending else (left_val <= right_val)
            if take_left:
                merged.append(left[i])
                i += 1
            else:
                merged.append(right[j])
                j += 1

        while i < len(left):
            merged.append(left[i])
            i += 1

        while j < len(right):
            merged.append(right[j])
            j += 1

        return merged

    return _merge_sort(copied), metrics


def merge_sort(
    records: list[dict[str, Any]],
    key: str,
    descending: bool = False,
) -> list[dict[str, Any]]:
    """Sort location records using Merge Sort without mutating input."""
    sorted_records, _ = merge_sort_with_metrics(records, key, descending=descending)
    return sorted_records


def sort_records(
    records: list[dict[str, Any]],
    key: str,
    algorithm: str = "merge",
    descending: bool = False,
) -> list[dict[str, Any]]:
    """Dispatch sorting to the selected algorithm ('insertion' or 'merge')."""
    algo = algorithm.strip().lower()
    if algo in {"insertion", "insertion_sort"}:
        return insertion_sort(records, key=key, descending=descending)
    if algo in {"merge", "merge_sort"}:
        return merge_sort(records, key=key, descending=descending)
    raise ValueError(
        f"Unsupported sorting algorithm '{algorithm}'. Choose 'insertion' or 'merge'."
    )
