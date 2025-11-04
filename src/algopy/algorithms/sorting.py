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


def selection_sort[T: Comparable](arr: list[T]) -> list[T]:
    """Sorts an array using the selection sort algorithm.

    Args:
        arr: An iterable of integers to be sorted.

    Returns:
        A new list containing the sorted integers.
    """
    n = len(arr)
    for i in range(n):
        idx_of_min = i
        for j in range(i, n):
            if arr[j] < arr[idx_of_min]:
                idx_of_min = j
        arr[i], arr[idx_of_min] = arr[idx_of_min], arr[i]
    return arr


def bubble_sort[T: Comparable](arr: list[T]) -> list[T]:
    """Sorts an array using the bubble sort algorithm.

    Args:
        arr: An iterable of integers to be sorted.

    Returns:
        A new list containing the sorted integers.
    """
    n = len(arr)
    for i in reversed(range(n)):
        has_swapped = False
        for j in range(i):
            if arr[j] > arr[j + 1]:
                has_swapped = True
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
        if not has_swapped:
            return arr
    return arr


def merge_sort[T: Comparable](arr: list[T]) -> list[T]:
    """Sorts an array using the merge sort algorithm.

    Args:
        arr: An iterable of integers to be sorted.

    Returns:
        A new list containing the sorted integers.
    """
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left_half = merge_sort(arr[:mid])
    right_half = merge_sort(arr[mid:])

    return _merge(left_half, right_half)


def _merge[T: Comparable](left: list[T], right: list[T]) -> list[T]:
    """Merges two sorted lists into a single sorted list.

    Args:
        left: The left sorted list.
        right: The right sorted list.

    Returns:
        A new list containing the merged and sorted elements.
    """
    merged = []
    left_index, right_index = 0, 0

    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1

    merged.extend(left[left_index:])
    merged.extend(right[right_index:])

    return merged


def quick_sort[T: Comparable](arr: list[T]) -> list[T]:
    """Sorts an array using the quick sort algorithm.

    Args:
        arr: An iterable of integers to be sorted.

    Returns:
        A new list containing the sorted integers.
    """
    if len(arr) <= 1:
        return arr

    pivot = arr[len(arr) // 2]
    left = []
    middle = []
    right = []

    for item in arr:
        if item < pivot:
            left.append(item)
        elif item == pivot:
            middle.append(item)
        else:
            right.append(item)

    return quick_sort(left) + middle + quick_sort(right)
