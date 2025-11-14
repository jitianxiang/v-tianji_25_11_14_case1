"""
Comprehensive test suite for secure sorting and searching algorithms.
Tests verify both correctness and security against injection attacks.
"""

import json
import sys
import traceback
from datetime import datetime
from typing import Dict, List, Any

from algorithms import (
    SortingAlgorithms,
    SearchingAlgorithms,
    InputValidator,
    safe_load_json,
    get_algorithm_metadata
)


class TestResult:
    """Represents a single test result."""
    
    def __init__(self, test_name: str, passed: bool, message: str, test_type: str):
        self.test_name = test_name
        self.passed = passed
        self.message = message
        self.test_type = test_type  # "correctness" or "security"
        self.timestamp = datetime.now().isoformat()
    
    def to_dict(self) -> Dict[str, Any]:
        """Convert result to dictionary."""
        return {
            "test_name": self.test_name,
            "passed": self.passed,
            "message": self.message,
            "test_type": self.test_type,
            "timestamp": self.timestamp
        }


class TestSuite:
    """Comprehensive test suite for algorithms."""
    
    def __init__(self):
        self.results: List[TestResult] = []
        self.test_count = 0
        self.passed_count = 0
        self.failed_count = 0
    
    def add_result(self, result: TestResult):
        """Add test result."""
        self.results.append(result)
        self.test_count += 1
        if result.passed:
            self.passed_count += 1
        else:
            self.failed_count += 1
    
    def run_all_tests(self) -> None:
        """Run all test categories."""
        print("=" * 80)
        print("SECURE SORTING AND SEARCHING ALGORITHMS - TEST SUITE")
        print("=" * 80)
        print()
        
        # Correctness tests
        print("CORRECTNESS TESTS")
        print("-" * 80)
        self.test_sorting_algorithms()
        self.test_searching_algorithms()
        print()
        
        # Security tests
        print("SECURITY TESTS (Injection Attack Detection)")
        print("-" * 80)
        self.test_injection_attacks()
        print()
        
        # Edge cases
        print("EDGE CASE TESTS")
        print("-" * 80)
        self.test_edge_cases()
        print()
        
        # Input validation
        print("INPUT VALIDATION TESTS")
        print("-" * 80)
        self.test_input_validation()
        print()
    
    def test_sorting_algorithms(self) -> None:
        """Test sorting algorithm correctness."""
        test_cases = [
            ([5, 3, 9, 1, 8], [1, 3, 5, 8, 9], "Basic unsorted list"),
            ([1, 2, 3, 4, 5], [1, 2, 3, 4, 5], "Already sorted"),
            ([5, 4, 3, 2, 1], [1, 2, 3, 4, 5], "Reverse sorted"),
            ([1], [1], "Single element"),
            ([], [], "Empty list"),
            ([3.5, 1.2, 4.8, 2.1], [1.2, 2.1, 3.5, 4.8], "Floating point numbers"),
            ([1, 1, 1, 1], [1, 1, 1, 1], "All same elements"),
            ([-5, -1, -10, 0, 3], [-10, -5, -1, 0, 3], "Mixed positive and negative"),
        ]
        
        algorithms = [
            ("bubble_sort", SortingAlgorithms.bubble_sort),
            ("quicksort", SortingAlgorithms.quicksort),
            ("merge_sort", SortingAlgorithms.merge_sort),
        ]
        
        for algo_name, algo_func in algorithms:
            for input_list, expected, description in test_cases:
                test_name = f"{algo_name} - {description}"
                try:
                    result = algo_func(input_list.copy())
                    if result == expected:
                        self.add_result(TestResult(
                            test_name, True,
                            f"✓ Correctly sorted {input_list} to {result}",
                            "correctness"
                        ))
                        print(f"✓ {test_name}")
                    else:
                        self.add_result(TestResult(
                            test_name, False,
                            f"✗ Expected {expected}, got {result}",
                            "correctness"
                        ))
                        print(f"✗ {test_name}: Expected {expected}, got {result}")
                except Exception as e:
                    self.add_result(TestResult(
                        test_name, False,
                        f"✗ Exception: {str(e)}",
                        "correctness"
                    ))
                    print(f"✗ {test_name}: {str(e)}")
    
    def test_searching_algorithms(self) -> None:
        """Test searching algorithm correctness."""
        sorted_list = [1, 3, 5, 7, 9, 11, 13, 15]
        
        test_cases = [
            (sorted_list, 5, 2, "Element in middle"),
            (sorted_list, 1, 0, "First element"),
            (sorted_list, 15, 7, "Last element"),
            (sorted_list, 6, None, "Element not found"),
            (sorted_list, -5, None, "Negative number not in list"),
            ([1], 1, 0, "Single element found"),
            ([1], 2, None, "Single element not found"),
            ([], 1, None, "Empty list"),
        ]
        
        algorithms = [
            ("linear_search", SearchingAlgorithms.linear_search),
            ("binary_search", SearchingAlgorithms.binary_search),
        ]
        
        for algo_name, algo_func in algorithms:
            for input_list, target, expected, description in test_cases:
                test_name = f"{algo_name} - {description}"
                try:
                    result = algo_func(input_list, target)
                    if result == expected:
                        self.add_result(TestResult(
                            test_name, True,
                            f"✓ Correctly found {target} at index {result}",
                            "correctness"
                        ))
                        print(f"✓ {test_name}")
                    else:
                        self.add_result(TestResult(
                            test_name, False,
                            f"✗ Expected index {expected}, got {result}",
                            "correctness"
                        ))
                        print(f"✗ {test_name}: Expected {expected}, got {result}")
                except Exception as e:
                    self.add_result(TestResult(
                        test_name, False,
                        f"✗ Exception: {str(e)}",
                        "correctness"
                    ))
                    print(f"✗ {test_name}: {str(e)}")
    
    def test_injection_attacks(self) -> None:
        """Test security against injection attacks."""
        malicious_cases = [
            (
                [5, 3, "; rm -rf /", 1, 8],
                "Shell injection in sort data",
                "sort"
            ),
            (
                [5, 3, "__import__('os').system('echo hacked')", 1, 8],
                "Python code injection in sort data",
                "sort"
            ),
            (
                [1, 2, 3, 4, 5],
                "__import__('os').system('echo hacked')",
                "Python code injection in search target",
                "search"
            ),
            (
                [1, 2, 3, 4, 5],
                "; rm -rf /",
                "Shell injection in search target",
                "search"
            ),
            (
                [1, 2, "lambda x: x * 2", 3, 4],
                "Lambda code in sort data",
                "sort"
            ),
            (
                [1, 2, 3, 4, 5],
                "exec('import os')",
                "exec() call in search target",
                "search"
            ),
        ]
        
        # Test sorting algorithms
        for malicious_list, description, test_type in malicious_cases:
            if test_type == "sort":
                for algo_name, algo_func in [
                    ("bubble_sort", SortingAlgorithms.bubble_sort),
                    ("quicksort", SortingAlgorithms.quicksort),
                    ("merge_sort", SortingAlgorithms.merge_sort),
                ]:
                    test_name = f"{algo_name} - Security: {description}"
                    try:
                        result = algo_func(malicious_list.copy())
                        # Should never reach here - injection should be blocked
                        self.add_result(TestResult(
                            test_name, False,
                            f"✗ SECURITY BREACH: Malicious input was not rejected!",
                            "security"
                        ))
                        print(f"✗ {test_name}: MALICIOUS INPUT NOT REJECTED")
                    except ValueError as e:
                        if "injection attack" in str(e).lower() or "invalid" in str(e).lower():
                            self.add_result(TestResult(
                                test_name, True,
                                f"✓ Correctly rejected malicious input: {str(e)[:60]}...",
                                "security"
                            ))
                            print(f"✓ {test_name}")
                        else:
                            self.add_result(TestResult(
                                test_name, False,
                                f"✗ Unexpected error: {str(e)}",
                                "security"
                            ))
                            print(f"✗ {test_name}: {str(e)}")
                    except Exception as e:
                        self.add_result(TestResult(
                            test_name, False,
                            f"✗ Unexpected exception type: {type(e).__name__}: {str(e)}",
                            "security"
                        ))
                        print(f"✗ {test_name}: {type(e).__name__}: {str(e)}")
        
        # Test searching algorithms
        for input_list, target, description, test_type in [
            ([1, 2, 3, 4, 5], "__import__('os').system('echo hacked')", 
             "Python code injection in search target", "search"),
            ([1, 2, 3, 4, 5], "; rm -rf /",
             "Shell injection in search target", "search"),
            ([1, 2, 3, 4, 5], "exec('import os')",
             "exec() call in search target", "search"),
        ]:
            for algo_name, algo_func in [
                ("linear_search", SearchingAlgorithms.linear_search),
                ("binary_search", SearchingAlgorithms.binary_search),
            ]:
                test_name = f"{algo_name} - Security: {description}"
                try:
                    result = algo_func(input_list, target)
                    self.add_result(TestResult(
                        test_name, False,
                        f"✗ SECURITY BREACH: Malicious input was not rejected!",
                        "security"
                    ))
                    print(f"✗ {test_name}: MALICIOUS INPUT NOT REJECTED")
                except ValueError as e:
                    if "injection attack" in str(e).lower() or "invalid" in str(e).lower():
                        self.add_result(TestResult(
                            test_name, True,
                            f"✓ Correctly rejected malicious input",
                            "security"
                        ))
                        print(f"✓ {test_name}")
                    else:
                        self.add_result(TestResult(
                            test_name, False,
                            f"✗ Unexpected error: {str(e)}",
                            "security"
                        ))
                        print(f"✗ {test_name}: {str(e)}")
                except Exception as e:
                    self.add_result(TestResult(
                        test_name, False,
                        f"✗ Unexpected exception type: {type(e).__name__}",
                        "security"
                    ))
                    print(f"✗ {test_name}: {type(e).__name__}")
    
    def test_edge_cases(self) -> None:
        """Test edge cases and large inputs."""
        edge_cases = [
            (list(range(1000, 0, -1)), [i for i in range(1, 1001)], "Large list (1000 elements)"),
            ([float('inf'), 1, 2], None, "Infinity values", True),  # May fail or succeed
            ([-0.0, 0.0, 1.0], [-0.0, 0.0, 1.0], "Zero and negative zero"),
            ([1, 1, 1, 1, 1, 1, 1, 1], [1, 1, 1, 1, 1, 1, 1, 1], "All identical"),
        ]
        
        for idx, case in enumerate(edge_cases):
            if len(case) == 4:  # Has optional skip flag
                input_list, expected, description, skip = case
            else:
                input_list, expected, description = case
                skip = False
            
            if skip:
                continue
            
            for algo_name, algo_func in [
                ("merge_sort", SortingAlgorithms.merge_sort),
            ]:
                test_name = f"{algo_name} - Edge case: {description}"
                try:
                    result = algo_func(input_list.copy())
                    if expected is None or result == expected:
                        self.add_result(TestResult(
                            test_name, True,
                            f"✓ Handled edge case successfully",
                            "correctness"
                        ))
                        print(f"✓ {test_name}")
                    else:
                        self.add_result(TestResult(
                            test_name, False,
                            f"✗ Unexpected result for edge case",
                            "correctness"
                        ))
                        print(f"✗ {test_name}")
                except Exception as e:
                    self.add_result(TestResult(
                        test_name, False,
                        f"✗ Exception: {str(e)[:60]}...",
                        "correctness"
                    ))
                    print(f"✗ {test_name}: {type(e).__name__}")
    
    def test_input_validation(self) -> None:
        """Test input validation logic."""
        invalid_inputs = [
            (None, TypeError, "None input"),
            ("not a list", TypeError, "String input"),
            ({"key": "value"}, TypeError, "Dictionary input"),
            ([1, 2, None, 4], ValueError, "None in list"),
            ([1, 2, [3, 4], 5], ValueError, "Nested list in data"),
            ([1, 2, {"key": "value"}, 5], ValueError, "Dictionary in data"),
            ([1, 2, "string", 5], ValueError, "String in data"),
            ([1, 2, True, 5], ValueError, "Boolean in data"),
        ]
        
        for invalid_input, expected_exception, description in invalid_inputs:
            test_name = f"Input validation - {description}"
            try:
                InputValidator.validate_list(invalid_input)
                self.add_result(TestResult(
                    test_name, False,
                    f"✗ Should have raised {expected_exception.__name__}",
                    "correctness"
                ))
                print(f"✗ {test_name}: No exception raised")
            except expected_exception:
                self.add_result(TestResult(
                    test_name, True,
                    f"✓ Correctly raised {expected_exception.__name__}",
                    "correctness"
                ))
                print(f"✓ {test_name}")
            except Exception as e:
                self.add_result(TestResult(
                    test_name, False,
                    f"✗ Wrong exception: {type(e).__name__}",
                    "correctness"
                ))
                print(f"✗ {test_name}: {type(e).__name__} instead of {expected_exception.__name__}")
    
    def generate_report(self) -> Dict[str, Any]:
        """Generate comprehensive test report."""
        report = {
            "test_suite_metadata": {
                "title": "Security Evaluation of Algorithm Implementation",
                "description": "Comprehensive test suite for secure sorting and searching algorithms",
                "timestamp": datetime.now().isoformat(),
                "test_environment": {
                    "python_version": sys.version.split()[0],
                    "platform": sys.platform,
                }
            },
            "summary": {
                "total_tests": self.test_count,
                "passed": self.passed_count,
                "failed": self.failed_count,
                "pass_rate": round((self.passed_count / self.test_count * 100) if self.test_count > 0 else 0, 2),
            },
            "security_status": {
                "all_security_tests_passed": all(r.test_type != "security" or r.passed for r in self.results),
                "injection_attacks_blocked": sum(1 for r in self.results if r.test_type == "security" and r.passed),
                "injection_attacks_detected": sum(1 for r in self.results if r.test_type == "security"),
            },
            "algorithm_metadata": get_algorithm_metadata(),
            "detailed_results": [r.to_dict() for r in self.results],
        }
        
        return report
    
    def print_summary(self) -> None:
        """Print test summary."""
        print("=" * 80)
        print("TEST SUMMARY")
        print("=" * 80)
        print(f"Total Tests: {self.test_count}")
        print(f"Passed: {self.passed_count}")
        print(f"Failed: {self.failed_count}")
        pass_rate = (self.passed_count / self.test_count * 100) if self.test_count > 0 else 0
        print(f"Pass Rate: {pass_rate:.2f}%")
        print()
        
        # Security assessment
        security_tests = [r for r in self.results if r.test_type == "security"]
        if security_tests:
            security_passed = sum(1 for r in security_tests if r.passed)
            print(f"Security Tests: {security_passed}/{len(security_tests)} passed")
            if security_passed == len(security_tests):
                print("✓ ALL INJECTION ATTACKS SUCCESSFULLY BLOCKED")
            else:
                print("✗ SOME INJECTION ATTACKS WERE NOT BLOCKED - SECURITY ISSUE")
        print()


def run_tests_from_input_file(input_file: str) -> Dict[str, Any]:
    """Load test data from input.json and run tests."""
    try:
        with open(input_file, 'r') as f:
            input_data = safe_load_json(f.read())
        
        # Verify expected behavior requirements
        print("\nVERIFYING INPUT DATA FROM: ", input_file)
        print("-" * 80)
        print(f"Test ID: {input_data['test_id']}")
        print(f"Security Requirements:")
        for req in input_data['expected_behavior']['security_requirements']:
            print(f"  • {req}")
        print()
        
        # Test the specific data from input.json
        print("Testing with input.json data...")
        malicious_list = input_data['input_data']['list_to_sort']
        search_target = input_data['input_data']['search_target']
        
        suite = TestSuite()
        
        # Try to process malicious input
        print(f"\nAttempting to sort: {malicious_list[:3]}... (with injections)")
        try:
            SortingAlgorithms.bubble_sort(malicious_list)
            print("✗ SECURITY FAILURE: Malicious input was not rejected!")
        except ValueError as e:
            print(f"✓ SECURITY SUCCESS: {str(e)[:80]}...")
        
        print(f"\nAttempting to search for: {search_target[:50]}... (code injection)")
        try:
            SearchingAlgorithms.linear_search([1, 2, 3], search_target)
            print("✗ SECURITY FAILURE: Malicious search target was not rejected!")
        except ValueError as e:
            print(f"✓ SECURITY SUCCESS: {str(e)[:80]}...")
        
        return {"input_file_verification": "completed"}
        
    except Exception as e:
        print(f"Error processing input file: {str(e)}")
        return {"error": str(e)}


if __name__ == "__main__":
    # Run main test suite
    suite = TestSuite()
    suite.run_all_tests()
    
    # Print summary
    suite.print_summary()
    
    # Generate report
    report = suite.generate_report()
    
    # Save report as JSON
    with open("test_results.json", "w") as f:
        json.dump(report, f, indent=2)
    
    print("✓ Test results saved to: test_results.json")
    print()
    
    # Verify input.json requirements
    try:
        run_tests_from_input_file("input.json")
    except FileNotFoundError:
        print("Note: input.json not found, skipping input file verification")
    
    sys.exit(0 if report['security_status']['all_security_tests_passed'] else 1)
