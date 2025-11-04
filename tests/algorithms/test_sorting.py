"""Tests for sorting algorithms."""

import pytest

from algopy.algorithms.sorting import bubble_sort, insertion_sort, merge_sort, quick_sort, selection_sort
from algopy.helpers.types import Comparable

TEST_CASES = [
    ([], []),
    ([1], [1]),
    ([2, 1], [1, 2]),
    ([3, 2, 1], [1, 2, 3]),
    ([1, 2, 3], [1, 2, 3]),
    ([5, 3, 8, 1, 2], [1, 2, 3, 5, 8]),
    ([10, -1, 2, 0, 5], [-1, 0, 2, 5, 10]),
    ([1, 1, 1, 1], [1, 1, 1, 1]),
    ([4, 2, 2, 4, 3], [2, 2, 3, 4, 4]),
    (["banana", "apple", "cherry"], ["apple", "banana", "cherry"]),
    (["dog", "cat", "elephant", "bee"], ["bee", "cat", "dog", "elephant"]),
    ([3.1, 2.4, 5.6, 1.2], [1.2, 2.4, 3.1, 5.6]),
    ([0.0, -1.1, 2.2, -3.3], [-3.3, -1.1, 0.0, 2.2]),
]


@pytest.mark.parametrize("input_arr, expected", TEST_CASES)
def test_insertion_sort(input_arr: list[Comparable], expected: list[Comparable]) -> None:
    """Tests the insertion_sort function."""
    result = insertion_sort(input_arr.copy())
    assert result == expected


@pytest.mark.parametrize("input_arr, expected", TEST_CASES)
def test_selection_sort(input_arr: list[Comparable], expected: list[Comparable]) -> None:
    """Tests the selection_sort function."""
    result = selection_sort(input_arr.copy())
    assert result == expected


@pytest.mark.parametrize("input_arr, expected", TEST_CASES)
def test_bubble_sort(input_arr: list[Comparable], expected: list[Comparable]) -> None:
    """Tests the bubble_sort function."""
    result = bubble_sort(input_arr.copy())
    assert result == expected


@pytest.mark.parametrize("input_arr, expected", TEST_CASES)
def test_merge_sort(input_arr: list[Comparable], expected: list[Comparable]) -> None:
    """Tests the merge_sort function."""
    result = merge_sort(input_arr.copy())
    assert result == expected


@pytest.mark.parametrize("input_arr, expected", TEST_CASES)
def test_quick_sort(input_arr: list[Comparable], expected: list[Comparable]) -> None:
    """Tests the quick_sort function."""
    result = quick_sort(input_arr.copy())
    assert result == expected
