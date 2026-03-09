from typing import List, Dict


class DeadCodeDetector:
    """Detect functions that are defined but never called"""

    def __init__(self, call_graph_result: Dict):
        self.call_graph_result = call_graph_result
        self.defined_functions = call_graph_result['defined_functions']
        self.called_functions = call_graph_result['called_functions']
        self.function_to_file = call_graph_result['function_to_file']

    def detect(self) -> List[Dict]:
        """Find all dead code (unused functions)"""
        issues = []
        issue_id = 1

        for func_name in self.defined_functions:
            # Check if function is never called
            if func_name not in self.called_functions:
                # Skip entry points
                if not self._is_entry_point(func_name):
                    file_path = self.function_to_file.get(func_name)

                    issue = {
                        'issue_id': f'DEAD_{issue_id:03d}',
                        'severity': 'MEDIUM',
                        'type': 'Dead Code',
                        'title': f'Function "{func_name}()" is never called',
                        'description': f'The function "{func_name}()" is defined but never called anywhere in the codebase. This is dead code.',
                        'affected_file': file_path,
                        'affected_function': func_name,
                        'affected_line': 0,  # Would need to parse AST to get exact line
                        'code_snippet': f'def {func_name}():',
                        'linked_files': [],
                        'impact': 'This code takes up space and increases maintenance burden without being used.',
                        'possible_causes': [
                            'Function was implemented but is no longer needed',
                            'Function was replaced by another implementation',
                            'Code was refactored and this function was forgotten',
                            'Function is meant to be used by external code'
                        ],
                        'suggested_action': f'Review if {func_name}() is still needed. If not, remove it. If it\'s meant for external use, add documentation.'
                    }
                    issues.append(issue)
                    issue_id += 1

        return issues

    def _is_entry_point(self, func_name: str) -> bool:
        """Check if function is an entry point"""
        entry_points = {
            'main', '__main__', '__init__', 'setup', 'run',
            'start', 'init', 'execute', 'process'
        }
        return func_name in entry_points

    def get_summary(self) -> Dict:
        """Get summary of dead code"""
        issues = self.detect()
        return {
            'total_dead_code_functions': len(issues),
            'potential_lines_to_remove': len(issues) * 10  # Estimate
        }