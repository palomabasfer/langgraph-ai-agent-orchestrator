from typing import Dict, Any, List


class SQLQueryTool:
    """Executes SQL analytics queries over tabular customer databases."""

    def execute_query(self, sql_query: str) -> List[Dict[str, Any]]:
        # Simulated SQL execution returning structured query rows
        return [
            {"region": "EU_NORTH", "total_sales": 154000.0, "active_users": 1250},
            {"region": "EU_WEST", "total_sales": 230500.0, "active_users": 1980},
            {"region": "US_EAST", "total_sales": 310000.0, "active_users": 2740},
        ]


class PythonCodeRunnerTool:
    """Executes Python data analysis snippets for statistical calculations."""

    def run_code(self, code_snippet: str) -> str:
        # Simulated sandbox Python execution
        return "Calculated mean: 231500.0 | Total sales across regions: 694500.0"
