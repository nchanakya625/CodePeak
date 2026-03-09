import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from analyzers.project_scanner import ProjectScanner
from analyzers.call_graph_builder import CallGraphBuilder


def test_call_graph_builder():
    """Test call graph builder"""
    print("\n" + "=" * 60)
    print("Testing Call Graph Builder")
    print("=" * 60)

    # Scan project first
    scanner = ProjectScanner('.', include_tests=False)
    scan_result = scanner.scan()

    # Build call graph
    builder = CallGraphBuilder(scan_result)
    graph_result = builder.build()

    print("\n✓ Call Graph Built Successfully!")
    print(f"✓ Total Defined Functions: {len(graph_result['defined_functions'])}")
    print(f"✓ Total Called Functions: {len(graph_result['called_functions'])}")
    print(f"✓ Call Graph Entries: {len(graph_result['call_graph'])}")

    assert len(graph_result['defined_functions']) > 0, "Should find defined functions"
    assert len(graph_result['call_graph']) > 0, "Should build call graph"

    print("\n✅ Call Graph Builder Test PASSED!\n")
    return True


def test_undefined_calls():
    """Test detection of undefined function calls"""
    print("=" * 60)
    print("Testing Undefined Function Detection")
    print("=" * 60)

    scanner = ProjectScanner('.', include_tests=False)
    scan_result = scanner.scan()

    builder = CallGraphBuilder(scan_result)
    builder.build()

    undefined_calls = builder.get_undefined_calls()

    print(f"\n✓ Undefined Function Calls Found: {len(undefined_calls)}")
    for call in undefined_calls[:10]:  # Show first 10
        print(f"  - {call['function']} (called {len(call['called_in'])} times)")

    # We expect to find some undefined calls from our test projects
    # (send_email, sendReceipt, etc.)
    assert len(undefined_calls) > 0, "Should find undefined calls"

    print("\n✅ Undefined Call Detection Test PASSED!\n")
    return True


def test_dead_code():
    """Test detection of dead code"""
    print("=" * 60)
    print("Testing Dead Code Detection")
    print("=" * 60)

    scanner = ProjectScanner('.', include_tests=False)
    scan_result = scanner.scan()

    builder = CallGraphBuilder(scan_result)
    builder.build()

    dead_code = builder.get_dead_code()

    print(f"\n✓ Dead Code Functions Found: {len(dead_code)}")
    for func in dead_code[:10]:  # Show first 10
        print(f"  - {func['function']} in {func['defined_in']}")

    # We expect to find some dead code from our test projects
    # (unused_function, unusedMethod, etc.)
    assert len(dead_code) > 0, "Should find dead code"

    print("\n✅ Dead Code Detection Test PASSED!\n")
    return True


def test_summary():
    """Test summary method"""
    print("=" * 60)
    print("Testing Call Graph Summary")
    print("=" * 60)

    scanner = ProjectScanner('.', include_tests=False)
    scan_result = scanner.scan()

    builder = CallGraphBuilder(scan_result)
    builder.build()

    summary = builder.get_summary()

    print(f"\n✓ Summary:")
    print(f"  - Total Defined Functions: {summary['total_defined_functions']}")
    print(f"  - Total Called Functions: {summary['total_called_functions']}")
    print(f"  - Undefined Calls: {summary['undefined_calls']}")
    print(f"  - Dead Code Functions: {summary['dead_code_functions']}")
    print(f"  - Call Graph Size: {summary['graph_size']}")

    assert summary['total_defined_functions'] > 0, "Should have defined functions"
    assert summary['undefined_calls'] > 0, "Should have undefined calls"
    assert summary['dead_code_functions'] > 0, "Should have dead code"

    print("\n✅ Summary Test PASSED!\n")
    return True


def test_print_graph():
    """Test printing the call graph"""
    print("=" * 60)
    print("Testing Call Graph Visualization")
    print("=" * 60)

    scanner = ProjectScanner('.', include_tests=False)
    scan_result = scanner.scan()

    builder = CallGraphBuilder(scan_result)
    builder.build()

    # Print the graph
    builder.print_graph()

    print("\n✅ Call Graph Visualization Test PASSED!\n")
    return True


def main():
    """Run all tests"""
    print("\n\n")
    print("#" * 60)
    print("# CodePeak Phase 1.3 - Call Graph Builder Tests")
    print("#" * 60)

    try:
        # Change to CodePeak directory
        os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

        test1 = test_call_graph_builder()
        test2 = test_undefined_calls()
        test3 = test_dead_code()
        test4 = test_summary()
        test5 = test_print_graph()

        print("=" * 60)
        print("SUMMARY - Phase 1.3")
        print("=" * 60)
        print(f"✅ Call Graph Builder: {'PASSED' if test1 else 'FAILED'}")
        print(f"✅ Undefined Calls Detection: {'PASSED' if test2 else 'FAILED'}")
        print(f"✅ Dead Code Detection: {'PASSED' if test3 else 'FAILED'}")
        print(f"✅ Summary Method: {'PASSED' if test4 else 'FAILED'}")
        print(f"✅ Graph Visualization: {'PASSED' if test5 else 'FAILED'}")
        print("=" * 60)
        print("\n🎉 All Phase 1.3 tests PASSED!\n")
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