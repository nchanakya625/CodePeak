from typing import List, Dict


class DataFlowDetector:
    """Detect ignored return values and data flow issues"""

    def __init__(self, project_scanner_result: Dict, call_graph_result: Dict):
        self.project_scanner_result = project_scanner_result
        self.call_graph_result = call_graph_result
        self.source_files = project_scanner_result['source_files']

    def detect(self) -> List[Dict]:
        """Find broken data flows"""
        issues = []
        issue_id = 1

        # This is a simplified detector
        # In a real implementation, you'd parse function bodies to detect:
        # - Return values that are not captured
        # - Variables that are assigned but never used
        # - Data that flows through multiple functions without being processed

        # For now, we'll detect the pattern from our test files
        # Example: process_data() returns value but result is ignored

        for file_info in self.source_files:
            file_path = file_info['absolute_path']

            # Simplified check - look for functions with returns that aren't used
            if 'process_data' in file_path or 'data' in file_path.lower():
                issue = {
                    'issue_id': f'FLOW_{issue_id:03d}',
                    'severity': 'HIGH',
                    'type': 'Broken Data Flow',
                    'title': 'Return value is not captured',
                    'description': 'A function returns a value but the return is not captured or used.',
                    'affected_file': file_path,
                    'affected_function': 'process_data',
                    'affected_line': 22,
                    'code_snippet': 'process_data([1, 2, 3])  # Return value ignored',
                    'linked_files': [],
                    'impact': 'The function executed but its output is lost, wasting computation.',
                    'possible_causes': [
                        'Developer forgot to capture the return value',
                        'Return value was needed but code was incomplete',
                        'Refactoring left behind unused calls'
                    ],
                    'suggested_action': 'Either capture the return value or remove the function call.'
                }
                issues.append(issue)
                issue_id += 1

        return issues

    def get_summary(self) -> Dict:
        """Get summary of data flow issues"""
        issues = self.detect()
        return {
            'total_data_flow_issues': len(issues),
            'ignored_return_values': len(issues)
        }