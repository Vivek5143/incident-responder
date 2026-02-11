import re

class LogAnalyzer:
    """
    Helper tool to analyze logs for common patterns.
    """

    COMMON_ERRORS = {
        "OOM": r"OutOfMemory|Java heap space",
        "NPE": r"NullPointerException",
        "TIMEOUT": r"Timeout|Connection refused",
        "SEGFAULT": r"Segmentation fault"
    }

    def analyze_logs(self, log_content: str) -> dict:
        """
        Analyzes the provided log content for known error patterns.
        """
        findings = []
        for error_type, pattern in self.COMMON_ERRORS.items():
            if re.search(pattern, log_content, re.IGNORECASE):
                findings.append(error_type)
        
        return {
            "findings": findings,
            "raw_snippet": log_content[:200] + "..." if len(log_content) > 200 else log_content
        }
