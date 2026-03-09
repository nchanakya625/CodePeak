import os
from pathlib import Path
from typing import List, Dict, Tuple


class ProjectScanner:
    """Scan entire project folder and find all source files"""

    def __init__(self, root_path: str, include_tests: bool = True):
        self.root_path = root_path
        self.include_tests = include_tests
        self.supported_extensions = ['.java', '.py']
        self.excluded_dirs = {
            'node_modules', '.git', '.venv', '__pycache__',
            'target', 'build', '.idea', 'dist', '.pytest_cache',
            'venv', 'env', '.env', '.DS_Store', '.gradle'
        }
        self.test_patterns = {'test_', '_test.', 'tests'}

    def scan(self) -> Dict:
        """Scan project and return file inventory"""
        source_files = []
        test_files = []

        # Walk through all directories
        for root, dirs, files in os.walk(self.root_path):
            # Remove excluded directories from traversal
            dirs[:] = [d for d in dirs if d not in self.excluded_dirs]

            # Process each file
            for file in files:
                # Check if file has supported extension
                if any(file.endswith(ext) for ext in self.supported_extensions):
                    file_path = os.path.join(root, file)
                    relative_path = os.path.relpath(file_path, self.root_path)

                    # Check if it's a test file
                    is_test = self._is_test_file(relative_path)

                    file_info = {
                        'file_id': f"FILE_{len(source_files) + len(test_files) + 1:03d}",
                        'path': relative_path,
                        'absolute_path': file_path,
                        'language': self._get_language(file),
                        'is_test_file': is_test
                    }

                    if is_test and self.include_tests:
                        test_files.append(file_info)
                    elif not is_test:
                        source_files.append(file_info)

        return {
            'root_path': self.root_path,
            'include_tests': self.include_tests,
            'total_files': len(source_files) + len(test_files),
            'total_source_files': len(source_files),
            'total_test_files': len(test_files),
            'source_files': source_files,
            'test_files': test_files if self.include_tests else []
        }

    def _is_test_file(self, file_path: str) -> bool:
        """Check if file is a test file based on naming patterns"""
        file_lower = file_path.lower()

        # Check for test patterns
        for pattern in self.test_patterns:
            if pattern in file_lower:
                return True

        return False

    def _get_language(self, filename: str) -> str:
        """Get language based on file extension"""
        if filename.endswith('.py'):
            return 'Python'
        elif filename.endswith('.java'):
            return 'Java'
        return 'Unknown'

    def get_source_files(self) -> List[Dict]:
        """Get only source files (not test files)"""
        scan_result = self.scan()
        return scan_result['source_files']

    def get_test_files(self) -> List[Dict]:
        """Get only test files"""
        scan_result = self.scan()
        return scan_result['test_files']

    def get_files_by_language(self, language: str) -> List[Dict]:
        """Get files filtered by language"""
        scan_result = self.scan()
        all_files = scan_result['source_files'] + scan_result['test_files']
        return [f for f in all_files if f['language'] == language]

    def get_summary(self) -> Dict:
        """Get summary of scan results"""
        scan_result = self.scan()

        return {
            'total_files': scan_result['total_files'],
            'source_files': scan_result['total_source_files'],
            'test_files': scan_result['total_test_files'],
            'python_files': len(self.get_files_by_language('Python')),
            'java_files': len(self.get_files_by_language('Java')),
            'test_included': self.include_tests
        }