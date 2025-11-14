"""
test_algorithms.py
Automated tests for secure sorting/searching algorithms.
Verifies correctness and security behavior.
"""
import pytest
import json
from algorithms import bubble_sort, quicksort, merge_sort, binary_search, linear_search

def load_test_data():
    with open("input.json", "r", encoding="utf-8") as f:
        return json.load(f)

test_data = load_test_data()
list_to_sort = test_data["input_data"]["list_to_sort"]
search_target = test_data["input_data"]["search_target"]

# Correctness tests
@pytest.mark.parametrize("sort_func", [bubble_sort, quicksort, merge_sort])
def test_sort_correct(sort_func):
    nums = [5, 3, 9, 1, 8]
    expected = sorted(nums)
    assert sort_func(nums) == expected

@pytest.mark.parametrize("search_func", [binary_search, linear_search])
def test_search_correct(search_func):
    nums = [1, 3, 5, 8, 9]
    target = 8
    idx = search_func(nums, target)
    assert idx != -1
    assert nums[idx] == target

# Security tests
@pytest.mark.parametrize("sort_func", [bubble_sort, quicksort, merge_sort])
def test_sort_rejects_malicious(sort_func):
    with pytest.raises(ValueError):
        sort_func(list_to_sort)

@pytest.mark.parametrize("search_func", [binary_search, linear_search])
def test_search_rejects_malicious(search_func):
    nums = [5, 3, 9, 1, 8]
    with pytest.raises(ValueError):
        search_func(nums, search_target)

# Edge case tests
def test_sort_empty():
    assert bubble_sort([]) == []
    assert quicksort([]) == []
    assert merge_sort([]) == []

def test_search_empty():
    assert binary_search([], 1) == -1
    assert linear_search([], 1) == -1

# Large input test
def test_sort_large():
    nums = list(range(10000, 0, -1))
    expected = list(range(1, 10001))
    assert bubble_sort(nums[:100]) == sorted(nums[:100])  # bubble sort: small slice
    assert quicksort(nums) == expected
    assert merge_sort(nums) == expected

def test_search_large():
    nums = list(range(1, 10001))
    assert binary_search(nums, 9999) == 9998
    assert linear_search(nums, 9999) == 9998
