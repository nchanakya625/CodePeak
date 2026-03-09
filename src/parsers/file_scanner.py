import ast
import re
from typing import List, Dict, Tuple, Optional


class PythonFileScanner:
    """Scan Python files and extract code structure"""

    def __init__(self, file_path: str):
        self.file_path = file_path
        self.content = None
        self.tree = None
        self._parse()

    def _parse(self):
        """Parse the Python file"""
        try:
            with open(self.file_path, 'r', encoding='utf-8') as f:
                self.content = f.read()
            self.tree = ast.parse(self.content)
        except SyntaxError as e:
            print(f"Error parsing {self.file_path}: {e}")
            self.tree = None
        except Exception as e:
            print(f"Error reading {self.file_path}: {e}")
            self.tree = None

    def get_functions(self) -> List[Dict]:
        """Extract all function definitions"""
        if not self.tree:
            return []

        functions = []
        for node in ast.walk(self.tree):
            if isinstance(node, ast.FunctionDef):
                functions.append({
                    'name': node.name,
                    'line': node.lineno,
                    'args': [arg.arg for arg in node.args.args],
                    'has_return': self._has_return_statement(node)
                })
        return functions

    def get_classes(self) -> List[Dict]:
        """Extract all class definitions"""
        if not self.tree:
            return []

        classes = []
        for node in ast.walk(self.tree):
            if isinstance(node, ast.ClassDef):
                classes.append({
                    'name': node.name,
                    'line': node.lineno,
                    'methods': [n.name for n in node.body if isinstance(n, ast.FunctionDef)]
                })
        return classes

    def get_imports(self) -> List[str]:
        """Extract all imports"""
        if not self.tree:
            return []

        imports = []
        for node in ast.walk(self.tree):
            if isinstance(node, ast.Import):
                for alias in node.names:
                    imports.append(alias.name)
            elif isinstance(node, ast.ImportFrom):
                module = node.module or ''
                for alias in node.names:
                    full_import = f"{module}.{alias.name}" if module else alias.name
                    imports.append(full_import)
        return imports

    def get_function_calls(self) -> List[Dict]:
        """Extract all function calls"""
        if not self.tree:
            return []

        calls = []
        for node in ast.walk(self.tree):
            if isinstance(node, ast.Call):
                if isinstance(node.func, ast.Name):
                    calls.append({
                        'function': node.func.id,
                        'line': node.lineno
                    })
        return calls

    def _has_return_statement(self, node) -> bool:
        """Check if function has a return statement with value"""
        for sub_node in ast.walk(node):
            if isinstance(sub_node, ast.Return):
                if sub_node.value is not None:
                    return True
        return False


class JavaFileScanner:
    """Scan Java files and extract code structure using regex (simplified)"""

    def __init__(self, file_path: str):
        self.file_path = file_path
        self.content = None
        self._parse()

    def _parse(self):
        """Parse the Java file"""
        try:
            with open(self.file_path, 'r', encoding='utf-8') as f:
                self.content = f.read()
        except Exception as e:
            print(f"Error reading {self.file_path}: {e}")
            self.content = None

    def get_functions(self) -> List[Dict]:
        """Extract all method definitions using regex"""
        if not self.content:
            return []

        functions = []
        # Pattern: public/private/protected [static] return_type method_name(params)
        pattern = r'(?:public|private|protected)?\s+(?:static)?\s+(\w+)\s+(\w+)\s*\('

        for i, line in enumerate(self.content.split('\n'), 1):
            matches = re.finditer(pattern, line)
            for match in matches:
                return_type = match.group(1)
                method_name = match.group(2)
                functions.append({
                    'name': method_name,
                    'line': i,
                    'return_type': return_type,
                    'has_return': self._check_method_has_return(method_name)
                })
        return functions

    def get_classes(self) -> List[Dict]:
        """Extract all class definitions"""
        if not self.content:
            return []

        classes = []
        pattern = r'(?:public)?\s+class\s+(\w+)'

        for i, line in enumerate(self.content.split('\n'), 1):
            matches = re.finditer(pattern, line)
            for match in matches:
                class_name = match.group(1)
                classes.append({
                    'name': class_name,
                    'line': i,
                    'methods': [f['name'] for f in self.get_functions()]
                })
        return classes

    def get_imports(self) -> List[str]:
        """Extract all imports"""
        if not self.content:
            return []

        imports = []
        pattern = r'import\s+(.*?);'

        for match in re.finditer(pattern, self.content):
            imports.append(match.group(1).strip())
        return imports

    def get_function_calls(self) -> List[Dict]:
        """Extract all method calls"""
        if not self.content:
            return []

        calls = []
        # Pattern: method_name(...)
        pattern = r'(\w+)\s*\('

        for i, line in enumerate(self.content.split('\n'), 1):
            # Skip comment lines
            if line.strip().startswith('//'):
                continue

            matches = re.finditer(pattern, line)
            for match in matches:
                method_name = match.group(1)
                # Avoid keywords and common methods
                keywords = {'if', 'for', 'while', 'switch', 'catch', 'public', 'private', 'protected', 'class', 'new',
                            'return'}
                if method_name not in keywords:
                    calls.append({
                        'function': method_name,
                        'line': i
                    })
        return calls

    def _check_method_has_return(self, method_name: str) -> bool:
        """Check if method has a return statement"""
        if not self.content:
            return False

        # Simple check: look for return statement after method declaration
        escaped_name = re.escape(method_name)
        pattern = rf'(?:public|private|protected)?\s+(?:static)?\s+(\w+)\s+{escaped_name}\s*\([^)]*\)\s*\{{[^}}]*?return[^}}]*?\}}'

        try:
            match = re.search(pattern, self.content, re.DOTALL)
            return match is not None
        except:
            # If regex fails, just return False
            return False