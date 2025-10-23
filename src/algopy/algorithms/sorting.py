"""Sorting algorithms implementations."""

from typing import TypeVar

from algopy.helpers.types import Comparable

T = TypeVar("T", bound=Comparable)


def insertion_sort[T: Comparable](arr: list[T]) -> list[T]:
    """Sorts an array using the insertion sort algorithm.

    Args:
        arr: An iterable of integers to be sorted.

    Returns:
        A new list containing the sorted integers.
    """
    for index in range(1, len(arr)):
        current_index = index
        while current_index > 0 and arr[current_index] < arr[current_index - 1]:
            arr[current_index], arr[current_index - 1] = (
                arr[current_index - 1],
                arr[current_index],
            )
            current_index -= 1
    return arr
