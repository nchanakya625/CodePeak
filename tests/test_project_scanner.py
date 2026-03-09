import sys
import os

# Add src to path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'src'))

from analyzers.project_scanner import ProjectScanner


def test_project_scanner_with_tests():
    """Test project scanner with test files included"""
    print("\n" + "=" * 60)
    print("Testing Project Scanner (With Test Files)")
    print("=" * 60)

    scanner = ProjectScanner('.', include_tests=True)
    result = scanner.scan()

    print(f"\n✓ Root Path: {result['root_path']}")
    print(f"✓ Total Files: {result['total_files']}")
    print(f"✓ Source Files: {result['total_source_files']}")
    print(f"✓ Test Files: {result['total_test_files']}")

    print("\n✓ Source Files Found:")
    for file in result['source_files'][:10]:  # Show first 10
        print(f"  - {file['path']} ({file['language']})")

    print("\n✓ Test Files Found:")
    for file in result['test_files'][:10]:  # Show first 10
        print(f"  - {file['path']} ({file['language']})")

    assert result['total_source_files'] > 0, "Should find source files"
    assert any(f['path'].endswith('.py') for f in result['source_files']), "Should find Python files"
    assert any(f['path'].endswith('.java') for f in result['source_files']), "Should find Java files"

    print("\n✅ Project Scanner Test (With Tests) PASSED!\n")
    return True


def test_project_scanner_without_tests():
    """Test project scanner with test files excluded"""
    print("=" * 60)
    print("Testing Project Scanner (Without Test Files)")
    print("=" * 60)

    scanner = ProjectScanner('.', include_tests=False)
    result = scanner.scan()

    print(f"\n✓ Root Path: {result['root_path']}")
    print(f"✓ Total Files: {result['total_files']}")
    print(f"✓ Source Files: {result['total_source_files']}")
    print(f"✓ Test Files: {result['total_test_files']}")

    assert result['total_test_files'] == 0, "Should have no test files when excluded"
    assert result['total_source_files'] > 0, "Should still have source files"

    print("\n✅ Project Scanner Test (Without Tests) PASSED!\n")
    return True


def test_get_summary():
    """Test summary method"""
    print("=" * 60)
    print("Testing Project Scanner Summary")
    print("=" * 60)

    scanner = ProjectScanner('.', include_tests=True)
    summary = scanner.get_summary()

    print(f"\n✓ Summary:")
    print(f"  - Total Files: {summary['total_files']}")
    print(f"  - Source Files: {summary['source_files']}")
    print(f"  - Test Files: {summary['test_files']}")
    print(f"  - Python Files: {summary['python_files']}")
    print(f"  - Java Files: {summary['java_files']}")
    print(f"  - Test Included: {summary['test_included']}")

    assert summary['python_files'] > 0, "Should find Python files"
    assert summary['java_files'] > 0, "Should find Java files"

    print("\n✅ Summary Test PASSED!\n")
    return True


def test_get_files_by_language():
    """Test filtering files by language"""
    print("=" * 60)
    print("Testing Filter by Language")
    print("=" * 60)

    scanner = ProjectScanner('.', include_tests=True)

    python_files = scanner.get_files_by_language('Python')
    java_files = scanner.get_files_by_language('Java')

    print(f"\n✓ Python Files: {len(python_files)}")
    for file in python_files[:5]:
        print(f"  - {file['path']}")

    print(f"\n✓ Java Files: {len(java_files)}")
    for file in java_files[:5]:
        print(f"  - {file['path']}")

    assert len(python_files) > 0, "Should find Python files"
    assert len(java_files) > 0, "Should find Java files"
    assert all(f['language'] == 'Python' for f in python_files), "All should be Python"
    assert all(f['language'] == 'Java' for f in java_files), "All should be Java"

    print("\n✅ Filter by Language Test PASSED!\n")
    return True


def main():
    """Run all tests"""
    print("\n\n")
    print("#" * 60)
    print("# CodePeak Phase 1.2 - Project Scanner Tests")
    print("#" * 60)

    try:
        # Change to CodePeak directory
        os.chdir(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

        test1 = test_project_scanner_with_tests()
        test2 = test_project_scanner_without_tests()
        test3 = test_get_summary()
        test4 = test_get_files_by_language()

        print("=" * 60)
        print("SUMMARY - Phase 1.2")
        print("=" * 60)
        print(f"✅ Project Scanner (With Tests): {'PASSED' if test1 else 'FAILED'}")
        print(f"✅ Project Scanner (Without Tests): {'PASSED' if test2 else 'FAILED'}")
        print(f"✅ Summary Method: {'PASSED' if test3 else 'FAILED'}")
        print(f"✅ Filter by Language: {'PASSED' if test4 else 'FAILED'}")
        print("=" * 60)
        print("\n🎉 All Phase 1.2 tests PASSED!\n")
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