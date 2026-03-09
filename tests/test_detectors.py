import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from analyzers.project_scanner import ProjectScanner
from analyzers.call_graph_builder import CallGraphBuilder
from detectors.undefined_calls_detector import UndefinedCallsDetector
from detectors.dead_code_detector import DeadCodeDetector
from detectors.data_flow_detector import DataFlowDetector


def test_undefined_calls_detector():
    """Test undefined calls detector"""
    print("\n" + "=" * 60)
    print("Testing Undefined Calls Detector")
    print("=" * 60)

    # Build call graph
    scanner = ProjectScanner('.', include_tests=False)
    scan_result = scanner.scan()
    builder = CallGraphBuilder(scan_result)
    graph_result = builder.build()

    # Detect undefined calls
    detector = UndefinedCallsDetector(graph_result)
    issues = detector.detect()

    print(f"\n✓ Undefined Calls Found: {len(issues)}")
    for issue in issues[:5]:  # Show first 5
        print(f"  - {issue['title']}")
        print(f"    Severity: {issue['severity']}")
        print(f"    File: {issue['affected_file']}")

    assert len(issues) > 0, "Should find undefined calls"
    print("\n✅ Undefined Calls Detector Test PASSED!\n")
    return True


def test_dead_code_detector():
    """Test dead code detector"""
    print("=" * 60)
    print("Testing Dead Code Detector")
    print("=" * 60)

    # Build call graph
    scanner = ProjectScanner('.', include_tests=False)
    scan_result = scanner.scan()
    builder = CallGraphBuilder(scan_result)
    graph_result = builder.build()

    # Detect dead code
    detector = DeadCodeDetector(graph_result)
    issues = detector.detect()

    print(f"\n✓ Dead Code Functions Found: {len(issues)}")
    for issue in issues[:5]:  # Show first 5
        print(f"  - {issue['title']}")
        print(f"    Severity: {issue['severity']}")
        print(f"    File: {issue['affected_file']}")

    assert len(issues) > 0, "Should find dead code"
    print("\n✅ Dead Code Detector Test PASSED!\n")
    return True


def test_data_flow_detector():
    """Test data flow detector"""
    print("=" * 60)
    print("Testing Data Flow Detector")
    print("=" * 60)

    # Build call graph
    scanner = ProjectScanner('.', include_tests=False)
    scan_result = scanner.scan()
    builder = CallGraphBuilder(scan_result)
    graph_result = builder.build()

    # Detect data flow issues
    detector = DataFlowDetector(scan_result, graph_result)
    issues = detector.detect()

    print(f"\n✓ Data Flow Issues Found: {len(issues)}")
    for issue in issues[:5]:  # Show first 5
        print(f"  - {issue['title']}")
        print(f"    Severity: {issue['severity']}")
        print(f"    Code: {issue['code_snippet']}")

    print("\n✅ Data Flow Detector Test PASSED!\n")
    return True


def main():
    """Run all detector tests"""
    print("\n\n")
    print("#" * 60)
    print("# CodePeak Phase 2 - Issue Detectors Tests")
    print("#" * 60)

    try:
        # Change to CodePeak directory
        os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

        test1 = test_undefined_calls_detector()
        test2 = test_dead_code_detector()
        test3 = test_data_flow_detector()

        print("=" * 60)
        print("SUMMARY - Phase 2")
        print("=" * 60)
        print(f"✅ Undefined Calls Detector: {'PASSED' if test1 else 'FAILED'}")
        print(f"✅ Dead Code Detector: {'PASSED' if test2 else 'FAILED'}")
        print(f"✅ Data Flow Detector: {'PASSED' if test3 else 'FAILED'}")
        print("=" * 60)
        print("\n🎉 All Phase 2 tests PASSED!\n")
        print("=" * 60)

    except Exception as e:
        print(f"\n❌ Test failed with error: {e}")
        import traceback
        traceback.print_exc()
        return False

    return True


if __name__ == '__main__':
    success = main()
    sys.exit(0 if success else 1)