import sys
import os

# Add src to path so we can import
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from parsers.file_scanner import PythonFileScanner, JavaFileScanner


def test_python_scanner():
    """Test Python file scanner"""
    print("\n" + "=" * 60)
    print("Testing Python File Scanner")
    print("=" * 60)

    scanner = PythonFileScanner('sample_projects/python_test/main.py')

    # Test function extraction
    functions = scanner.get_functions()
    print("\n✓ Python Functions Found:")
    for func in functions:
        print(f"  - {func['name']} (line {func['line']}, has_return={func['has_return']})")

    assert len(functions) > 0, "Should find functions"
    assert any(f['name'] == 'authenticate' for f in functions), "Should find authenticate function"

    # Test function calls
    calls = scanner.get_function_calls()
    print("\n✓ Python Function Calls Found:")
    for call in calls:
        print(f"  - {call['function']} (line {call['line']})")

    assert len(calls) > 0, "Should find function calls"
    assert any(c['function'] == 'validate_credentials' for c in calls), "Should find validate_credentials call"
    assert any(c['function'] == 'send_email' for c in calls), "Should find send_email call (undefined)"

    # Test imports
    imports = scanner.get_imports()
    print(f"\n✓ Python Imports Found: {imports}")

    # Test classes
    classes = scanner.get_classes()
    print(f"✓ Python Classes Found: {[c['name'] for c in classes]}")

    print("\n✅ Python Scanner Test PASSED!\n")
    return True


def test_java_scanner():
    """Test Java file scanner"""
    print("=" * 60)
    print("Testing Java File Scanner")
    print("=" * 60)

    scanner = JavaFileScanner('sample_projects/java_test/Main.java')

    # Test method extraction
    methods = scanner.get_functions()
    print("\n✓ Java Methods Found:")
    for method in methods:
        print(f"  - {method['name']} (line {method['line']}, return_type={method['return_type']})")

    assert len(methods) > 0, "Should find methods"
    assert any(m['name'] == 'main' for m in methods), "Should find main method"

    # Test method calls
    calls = scanner.get_function_calls()
    print("\n✓ Java Method Calls Found:")
    for call in calls:
        print(f"  - {call['function']} (line {call['line']})")

    assert len(calls) > 0, "Should find method calls"

    # Test imports
    imports = scanner.get_imports()
    print(f"\n✓ Java Imports Found: {imports}")

    # Test classes
    classes = scanner.get_classes()
    print(f"✓ Java Classes Found: {[c['name'] for c in classes]}")

    print("\n✅ Java Scanner Test PASSED!\n")
    return True


def main():
    """Run all tests"""
    print("\n\n")
    print("#" * 60)
    print("# CodePeak Phase 1.1 - File Scanner Tests")
    print("#" * 60)

    try:
        # Change to CodePeak directory
        os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

        python_pass = test_python_scanner()
        java_pass = test_java_scanner()

        print("=" * 60)
        print("SUMMARY")
        print("=" * 60)
        print(f"✅ Python Scanner: {'PASSED' if python_pass else 'FAILED'}")
        print(f"✅ Java Scanner: {'PASSED' if java_pass else 'FAILED'}")
        print("=" * 60)
        print("\n🎉 All tests PASSED! Phase 1.1 is complete!\n")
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