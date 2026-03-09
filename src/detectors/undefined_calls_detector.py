from typing import List, Dict


class UndefinedCallsDetector:
    """Detect function calls that are not defined"""

    def __init__(self, call_graph_result: Dict):
        self.call_graph_result = call_graph_result
        self.defined_functions = call_graph_result['defined_functions']
        self.called_functions = call_graph_result['called_functions']
        self.function_to_file = call_graph_result['function_to_file']

    def detect(self) -> List[Dict]:
        """Find all undefined function calls"""
        issues = []
        issue_id = 1

        for func_name, locations in self.called_functions.items():
            # Check if function is defined
            if func_name not in self.defined_functions:
                # Check if it's a builtin
                if not self._is_builtin(func_name):
                    for location in locations:
                        issue = {
                            'issue_id': f'UNDEF_{issue_id:03d}',
                            'severity': 'CRITICAL',
                            'type': 'Undefined Function Call',
                            'title': f'Function "{func_name}()" is not defined',
                            'description': f'The function "{func_name}()" is called but never defined anywhere in the codebase.',
                            'affected_file': location['file'],
                            'affected_function': self._find_caller(location['file'], location['line']),
                            'affected_line': location['line'],
                            'code_snippet': f'Call to {func_name}()',
                            'linked_files': [],
                            'impact': 'This will cause a runtime error when the code path is executed.',
                            'possible_causes': [
                                'Function is defined in an external library that is not imported',
                                'Function name is misspelled',
                                'Function was deleted but calls still exist',
                                'Function is defined in a missing dependency'
                            ],
                            'suggested_action': f'Either define {func_name}() or import it from the correct module.'
                        }
                        issues.append(issue)
                        issue_id += 1

        return issues

    def _is_builtin(self, func_name: str) -> bool:
        """Check if function is a builtin"""
        builtins = {
            # Python builtins
            'print', 'len', 'range', 'str', 'int', 'list', 'dict', 'set',
            'open', 'input', 'type', 'isinstance', 'super', 'property',
            'staticmethod', 'classmethod', 'enumerate', 'zip', 'map', 'filter',
            'sorted', 'sum', 'min', 'max', 'all', 'any', 'abs', 'round',
            'float', 'bool', 'tuple', 'frozenset', 'bytes', 'bytearray',
            'reversed', 'iter', 'next', 'callable', 'getattr', 'setattr',
            'hasattr', 'delattr', 'dir', 'vars', 'globals', 'locals',
            # Java builtins
            'println', 'print', 'toString', 'equals', 'hashCode', 'getClass',
            'System', 'System.out', 'System.out.println', 'System.out.print',
            'Scanner', 'ArrayList', 'HashMap', 'HashSet', 'String',
            'Integer', 'Double', 'Boolean', 'Object', 'Class', 'Exception'
        }

        return func_name in builtins

    def _find_caller(self, file_path: str, line_number: int) -> str:
        """Find which function contains this call (simplified)"""
        # This is a simplified version - in production you'd parse the AST
        return "unknown_function"

    def get_summary(self) -> Dict:
        """Get summary of undefined calls"""
        issues = self.detect()
        return {
            'total_issues': len(issues),
            'critical': len([i for i in issues if i['severity'] == 'CRITICAL']),
            'high': len([i for i in issues if i['severity'] == 'HIGH']),
            'medium': len([i for i in issues if i['severity'] == 'MEDIUM']),
            'low': len([i for i in issues if i['severity'] == 'LOW'])
        }