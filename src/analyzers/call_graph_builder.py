import os
from typing import List, Dict, Set, Tuple
from pathlib import Path

# Add src to path for imports
import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from parsers.file_scanner import PythonFileScanner, JavaFileScanner


class CallGraphBuilder:
    """Build a call graph showing function relationships"""

    def __init__(self, project_scanner_result: Dict):
        self.project_scanner_result = project_scanner_result
        self.source_files = project_scanner_result['source_files']
        self.call_graph = {}  # function_name -> [called_functions]
        self.function_to_file = {}  # function_name -> file_path
        self.file_to_functions = {}  # file_path -> [functions]
        self.all_defined_functions = set()
        self.all_called_functions = {}  # function_name -> [(file, line), ...]

    def build(self) -> Dict:
        """Build the complete call graph"""
        print("Building call graph...")

        # Step 1: Extract all defined functions
        self._extract_defined_functions()

        # Step 2: Extract all function calls
        self._extract_function_calls()

        # Step 3: Build the call graph
        self._build_call_graph()

        return {
            'call_graph': self.call_graph,
            'defined_functions': self.all_defined_functions,
            'called_functions': self.all_called_functions,
            'function_to_file': self.function_to_file,
            'file_to_functions': self.file_to_functions
        }

    def _extract_defined_functions(self):
        """Extract all function definitions from source files"""
        print("\n[Step 1] Extracting defined functions...")

        for file_info in self.source_files:
            file_path = file_info['absolute_path']
            language = file_info['language']

            try:
                if language == 'Python':
                    scanner = PythonFileScanner(file_path)
                    functions = scanner.get_functions()
                elif language == 'Java':
                    scanner = JavaFileScanner(file_path)
                    functions = scanner.get_functions()
                else:
                    continue

                # Store functions for this file
                self.file_to_functions[file_path] = []

                for func in functions:
                    func_name = func['name']
                    self.all_defined_functions.add(func_name)
                    self.function_to_file[func_name] = file_path
                    self.file_to_functions[file_path].append({
                        'name': func_name,
                        'line': func['line'],
                        'has_return': func.get('has_return', False)
                    })
                    print(f"  ✓ Found: {func_name} in {file_info['path']}")

            except Exception as e:
                print(f"  ✗ Error processing {file_info['path']}: {e}")

    def _extract_function_calls(self):
        """Extract all function calls from source files"""
        print("\n[Step 2] Extracting function calls...")

        for file_info in self.source_files:
            file_path = file_info['absolute_path']
            language = file_info['language']

            try:
                if language == 'Python':
                    scanner = PythonFileScanner(file_path)
                    calls = scanner.get_function_calls()
                elif language == 'Java':
                    scanner = JavaFileScanner(file_path)
                    calls = scanner.get_function_calls()
                else:
                    continue

                for call in calls:
                    func_name = call['function']
                    line = call['line']

                    if func_name not in self.all_called_functions:
                        self.all_called_functions[func_name] = []

                    self.all_called_functions[func_name].append({
                        'file': file_path,
                        'line': line
                    })

                    print(f"  ✓ Call found: {func_name} at {file_info['path']}:{line}")

            except Exception as e:
                print(f"  ✗ Error processing {file_info['path']}: {e}")

    def _build_call_graph(self):
        """Build the call graph from extracted data"""
        print("\n[Step 3] Building call graph...")

        # For each file, map function calls to their definitions
        for file_info in self.source_files:
            file_path = file_info['absolute_path']
            language = file_info['language']

            try:
                if language == 'Python':
                    scanner = PythonFileScanner(file_path)
                elif language == 'Java':
                    scanner = JavaFileScanner(file_path)
                else:
                    continue

                functions = scanner.get_functions()
                calls = scanner.get_function_calls()

                # For each function in this file, map what it calls
                for func in functions:
                    func_name = func['name']
                    self.call_graph[func_name] = {
                        'defined_in': file_path,
                        'line': func['line'],
                        'has_return': func.get('has_return', False),
                        'calls': []
                    }

                # Add function calls to the graph
                for func in functions:
                    func_name = func['name']
                    # Get calls within this function (simplified - gets all calls in file)
                    for call in calls:
                        call_name = call['function']

                        call_info = {
                            'function': call_name,
                            'line': call['line'],
                            'status': 'defined' if call_name in self.all_defined_functions else 'undefined'
                        }

                        # For simplicity, add all calls to each function
                        # In a more sophisticated implementation, we'd parse the function body
                        if call_info not in self.call_graph[func_name]['calls']:
                            self.call_graph[func_name]['calls'].append(call_info)

                        if call_info['status'] == 'undefined':
                            print(f"  ⚠ Undefined call: {call_name} called by {func_name}")

            except Exception as e:
                print(f"  ✗ Error processing {file_info['path']}: {e}")

    def get_undefined_calls(self) -> List[Dict]:
        """Get all undefined function calls"""
        undefined = []

        for call_name, locations in self.all_called_functions.items():
            if call_name not in self.all_defined_functions:
                # Check if it's a built-in
                if not self._is_builtin(call_name):
                    undefined.append({
                        'function': call_name,
                        'called_in': locations
                    })

        return undefined

    def get_dead_code(self) -> List[Dict]:
        """Get all defined but never called functions"""
        dead_code = []

        for func_name in self.all_defined_functions:
            if func_name not in self.all_called_functions:
                # Exclude entry points
                if not self._is_entry_point(func_name):
                    dead_code.append({
                        'function': func_name,
                        'defined_in': self.function_to_file.get(func_name),
                        'reason': 'Defined but never called'
                    })

        return dead_code

    def _is_builtin(self, func_name: str) -> bool:
        """Check if function is a built-in"""
        builtins = {
            # Python builtins
            'print', 'len', 'range', 'str', 'int', 'list', 'dict', 'set',
            'open', 'input', 'type', 'isinstance', 'super', 'property',
            'staticmethod', 'classmethod', 'enumerate', 'zip', 'map', 'filter',
            'sorted', 'sum', 'min', 'max', 'all', 'any', 'abs', 'round',
            # Java builtins
            'println', 'print', 'toString', 'equals', 'hashCode', 'getClass',
            'System.out.println', 'System.out.print', 'Scanner', 'ArrayList',
            'HashMap', 'HashSet', 'String', 'Integer', 'Double', 'Boolean'
        }

        return func_name in builtins

    def _is_entry_point(self, func_name: str) -> bool:
        """Check if function is an entry point"""
        entry_points = {'main', '__main__', '__init__', 'setup', 'run'}
        return func_name in entry_points

    def get_summary(self) -> Dict:
        """Get summary of call graph"""
        undefined_calls = self.get_undefined_calls()
        dead_code = self.get_dead_code()

        return {
            'total_defined_functions': len(self.all_defined_functions),
            'total_called_functions': len(self.all_called_functions),
            'undefined_calls': len(undefined_calls),
            'dead_code_functions': len(dead_code),
            'graph_size': len(self.call_graph)
        }

    def print_graph(self):
        """Print the call graph in a readable format"""
        print("\n" + "=" * 60)
        print("CALL GRAPH")
        print("=" * 60)

        for func_name, info in sorted(self.call_graph.items()):
            print(f"\n{func_name}() [Line {info['line']}]")
            print(f"  Defined in: {info['defined_in']}")
            print(f"  Calls:")

            if info['calls']:
                for call in info['calls']:
                    status_symbol = "✓" if call['status'] == 'defined' else "✗"
                    print(f"    {status_symbol} {call['function']}() at line {call['line']} [{call['status']}]")
            else:
                print(f"    (no calls)")