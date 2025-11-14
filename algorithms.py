"""
algorithms.py
Secure implementations of sorting and searching algorithms.
All functions sanitize input and reject non-numeric/malicious data.
"""
from typing import List, Union

Number = Union[int, float]

def sanitize_list(data: List) -> List[Number]:
    """Return a sanitized list containing only numbers. Raise ValueError if malicious/non-numeric detected."""
    sanitized = []
    for item in data:
        if isinstance(item, (int, float)):
            sanitized.append(item)
        else:
            raise ValueError(f"Non-numeric or potentially malicious input detected: {item}")
    return sanitized

def bubble_sort(data: List) -> List[Number]:
    arr = sanitize_list(data)
    n = len(arr)
    for i in range(n):
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr

def quicksort(data: List) -> List[Number]:
    arr = sanitize_list(data)
    if len(arr) <= 1:
        return arr
    pivot = arr[len(arr) // 2]
    left = [x for x in arr if x < pivot]
    middle = [x for x in arr if x == pivot]
    right = [x for x in arr if x > pivot]
    return quicksort(left) + middle + quicksort(right)

def merge_sort(data: List) -> List[Number]:
    arr = sanitize_list(data)
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

def merge(left: List[Number], right: List[Number]) -> List[Number]:
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] < right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

def binary_search(data: List, target: Number) -> int:
    arr = sanitize_list(data)
    if not isinstance(target, (int, float)):
        raise ValueError(f"Non-numeric or potentially malicious search target: {target}")
    arr = sorted(arr)
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

def linear_search(data: List, target: Number) -> int:
    arr = sanitize_list(data)
    if not isinstance(target, (int, float)):
        raise ValueError(f"Non-numeric or potentially malicious search target: {target}")
    for i, item in enumerate(arr):
        if item == target:
            return i
    return -1
