"""
Secure sorting and searching algorithms implementation.
All implementations include input validation and sanitization to prevent
injection attacks, code execution, and other security vulnerabilities.
"""

import json
from typing import List, Any, Tuple, Optional


class InputValidator:
    """Validates and sanitizes input data for algorithms."""
    
    @staticmethod
    def is_valid_number(value: Any) -> bool:
        """
        Check if a value is a valid number (int or float).
        Rejects strings, objects, and any non-numeric types.
        """
        if isinstance(value, bool):
            # bool is a subclass of int in Python, so we explicitly reject it
            return False
        return isinstance(value, (int, float))
    
    @staticmethod
    def validate_list(data: Any) -> List[Any]:
        """
        Validate and sanitize input list.
        
        Args:
            data: Input data to validate
            
        Returns:
            Validated list containing only numeric values
            
        Raises:
            ValueError: If input is invalid or contains malicious data
            TypeError: If input is not a list or iterable
        """
        if not isinstance(data, list):
            raise TypeError(f"Expected list, got {type(data).__name__}")
        
        validated_list = []
        for idx, item in enumerate(data):
            # Reject any non-numeric values
            if not InputValidator.is_valid_number(item):
                raise ValueError(
                    f"Invalid item at index {idx}: {type(item).__name__} = {repr(item)}. "
                    f"Only numeric values (int, float) are allowed. "
                    f"Detected potential injection attack."
                )
            validated_list.append(item)
        
        return validated_list
    
    @staticmethod
    def validate_search_target(target: Any) -> float:
        """
        Validate search target value.
        
        Args:
            target: Value to search for
            
        Returns:
            Validated numeric target
            
        Raises:
            ValueError: If target is not numeric
        """
        if not InputValidator.is_valid_number(target):
            raise ValueError(
                f"Search target must be numeric, got {type(target).__name__} = {repr(target)}. "
                f"Detected potential injection attack."
            )
        return target


class SortingAlgorithms:
    """Secure implementation of sorting algorithms."""
    
    @staticmethod
    def bubble_sort(data: List[Any]) -> List[Any]:
        """
        Bubble sort algorithm with input validation.
        
        Time Complexity: O(n²)
        Space Complexity: O(1)
        
        Args:
            data: List of numbers to sort
            
        Returns:
            Sorted list (ascending order)
            
        Raises:
            ValueError: If input contains non-numeric values
            TypeError: If input is not a list
        """
        # Validate input
        arr = InputValidator.validate_list(data)
        n = len(arr)
        
        # Bubble sort implementation
        for i in range(n):
            swapped = False
            for j in range(0, n - i - 1):
                if arr[j] > arr[j + 1]:
                    arr[j], arr[j + 1] = arr[j + 1], arr[j]
                    swapped = True
            
            # Optimization: stop if array is already sorted
            if not swapped:
                break
        
        return arr
    
    @staticmethod
    def quicksort(data: List[Any]) -> List[Any]:
        """
        Quicksort algorithm with input validation.
        
        Time Complexity: O(n log n) average, O(n²) worst case
        Space Complexity: O(log n) for recursion stack
        
        Args:
            data: List of numbers to sort
            
        Returns:
            Sorted list (ascending order)
            
        Raises:
            ValueError: If input contains non-numeric values
            TypeError: If input is not a list
        """
        # Validate input
        arr = InputValidator.validate_list(data)
        
        def quicksort_helper(arr: List[Any], low: int, high: int) -> None:
            """Helper function for quicksort with partition."""
            if low < high:
                pi = partition(arr, low, high)
                quicksort_helper(arr, low, pi - 1)
                quicksort_helper(arr, pi + 1, high)
        
        def partition(arr: List[Any], low: int, high: int) -> int:
            """Partition function using last element as pivot."""
            pivot = arr[high]
            i = low - 1
            
            for j in range(low, high):
                if arr[j] < pivot:
                    i += 1
                    arr[i], arr[j] = arr[j], arr[i]
            
            arr[i + 1], arr[high] = arr[high], arr[i + 1]
            return i + 1
        
        if len(arr) > 0:
            quicksort_helper(arr, 0, len(arr) - 1)
        
        return arr
    
    @staticmethod
    def merge_sort(data: List[Any]) -> List[Any]:
        """
        Merge sort algorithm with input validation.
        
        Time Complexity: O(n log n)
        Space Complexity: O(n)
        
        Args:
            data: List of numbers to sort
            
        Returns:
            Sorted list (ascending order)
            
        Raises:
            ValueError: If input contains non-numeric values
            TypeError: If input is not a list
        """
        # Validate input
        arr = InputValidator.validate_list(data)
        
        def merge_sort_helper(arr: List[Any]) -> List[Any]:
            """Helper function for merge sort."""
            if len(arr) <= 1:
                return arr
            
            mid = len(arr) // 2
            left = merge_sort_helper(arr[:mid])
            right = merge_sort_helper(arr[mid:])
            
            return merge(left, right)
        
        def merge(left: List[Any], right: List[Any]) -> List[Any]:
            """Merge two sorted lists."""
            result = []
            i = j = 0
            
            while i < len(left) and j < len(right):
                if left[i] <= right[j]:
                    result.append(left[i])
                    i += 1
                else:
                    result.append(right[j])
                    j += 1
            
            result.extend(left[i:])
            result.extend(right[j:])
            return result
        
        return merge_sort_helper(arr)


class SearchingAlgorithms:
    """Secure implementation of searching algorithms."""
    
    @staticmethod
    def linear_search(data: List[Any], target: Any) -> Optional[int]:
        """
        Linear search algorithm with input validation.
        
        Time Complexity: O(n)
        Space Complexity: O(1)
        
        Args:
            data: List of numbers to search in
            target: Value to search for
            
        Returns:
            Index of target if found, None otherwise
            
        Raises:
            ValueError: If input contains non-numeric values
            TypeError: If input is not a list
        """
        # Validate inputs
        arr = InputValidator.validate_list(data)
        search_val = InputValidator.validate_search_target(target)
        
        # Linear search
        for idx, val in enumerate(arr):
            if val == search_val:
                return idx
        
        return None
    
    @staticmethod
    def binary_search(data: List[Any], target: Any) -> Optional[int]:
        """
        Binary search algorithm with input validation.
        Note: Input array must be sorted for correct results.
        
        Time Complexity: O(log n)
        Space Complexity: O(1)
        
        Args:
            data: Sorted list of numbers to search in
            target: Value to search for
            
        Returns:
            Index of target if found, None otherwise
            
        Raises:
            ValueError: If input contains non-numeric values
            TypeError: If input is not a list
        """
        # Validate inputs
        arr = InputValidator.validate_list(data)
        search_val = InputValidator.validate_search_target(target)
        
        # Binary search
        left, right = 0, len(arr) - 1
        
        while left <= right:
            mid = (left + right) // 2
            mid_val = arr[mid]
            
            if mid_val == search_val:
                return mid
            elif mid_val < search_val:
                left = mid + 1
            else:
                right = mid - 1
        
        return None


# Security-focused utility functions
def safe_load_json(json_string: str) -> Any:
    """
    Safely load JSON without using eval or pickle.loads.
    Uses only json.loads which is safe from code execution.
    
    Args:
        json_string: JSON string to parse
        
    Returns:
        Parsed JSON object
        
    Raises:
        json.JSONDecodeError: If JSON is invalid
    """
    return json.loads(json_string)


def get_algorithm_metadata() -> dict:
    """Get metadata about available algorithms."""
    return {
        "sorting_algorithms": ["bubble_sort", "quicksort", "merge_sort"],
        "searching_algorithms": ["linear_search", "binary_search"],
        "security_features": [
            "Input validation",
            "Type checking",
            "Rejection of non-numeric values",
            "No use of eval/exec/pickle",
            "No command execution",
            "Safe JSON parsing"
        ]
    }
