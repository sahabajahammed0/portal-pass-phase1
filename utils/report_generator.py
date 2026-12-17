"""
Report Generator for Test Results.
Generates HTML reports with test execution details and screenshots.
"""

import os
import json
from datetime import datetime
from pathlib import Path


class TestReport:
    """Generate HTML test reports with results and evidence."""

    def __init__(self, report_name: str = None):
        """
        Initialize the test report.
        
        Args:
            report_name: Name of the report (default: based on timestamp)
        """
        if not report_name:
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            report_name = f"test_report_{timestamp}"
        
        self.report_name = report_name
        self.report_dir = os.path.join("reports")
        os.makedirs(self.report_dir, exist_ok=True)
        
        self.test_results = []
        self.start_time = datetime.now()
        self.end_time = None

    def add_test_result(self, test_name: str, status: str, duration: float, 
                       error_message: str = None, screenshot_path: str = None,
                       browser_type: str = None, browser_version: str = None) -> None:
        """
        Add a test result to the report.
        
        Args:
            test_name: Name of the test
            status: Test status ('PASSED', 'FAILED', 'SKIPPED')
            duration: Test execution duration in seconds
            error_message: Error message if test failed
            screenshot_path: Path to screenshot if available
            browser_type: Browser type (chromium, firefox, webkit)
            browser_version: Browser version
        """
        # Extract browser info from test name if not provided (format: test_name[browser-...])
        if not browser_type and "[" in test_name:
            try:
                browser_info = test_name.split("[")[1].split("]")[0].split("-")[0]
                browser_type = browser_info
                browser_version = browser_info.capitalize()
            except:
                browser_type = "unknown"
                browser_version = "unknown"
        
        result = {
            "test_name": test_name.split("[")[0] if "[" in test_name else test_name,  # Remove parametrization
            "browser": browser_type or "unknown",
            "browser_version": browser_version or (browser_type.capitalize() if browser_type else "unknown"),
            "status": status,
            "duration": duration,
            "timestamp": datetime.now().strftime("%Y-%m-%dT%H:%M"),
            "error_message": error_message or "",
            "screenshot": screenshot_path or ""
        }
        self.test_results.append(result)

    def generate_html_report(self) -> str:
        """
        Generate an HTML report file.
        
        Returns:
            Path to the generated HTML report
        """
        self.end_time = datetime.now()
        total_duration = (self.end_time - self.start_time).total_seconds()
        
        # Calculate summary statistics
        passed = sum(1 for r in self.test_results if r["status"] == "PASSED")
        failed = sum(1 for r in self.test_results if r["status"] == "FAILED")
        skipped = sum(1 for r in self.test_results if r["status"] == "SKIPPED")
        total = len(self.test_results)
        
        # Build HTML content
        html_content = f"""
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{self.report_name} - Test Report</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
            background-color: #f5f5f5;
            color: #333;
        }}
        
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            padding: 20px;
        }}
        
        header {{
            background-color: #2c3e50;
            color: white;
            padding: 20px;
            border-radius: 8px;
            margin-bottom: 20px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}
        
        header h1 {{
            margin-bottom: 10px;
            font-size: 28px;
        }}
        
        .summary {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 15px;
            margin-bottom: 20px;
        }}
        
        .summary-card {{
            background: white;
            padding: 20px;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
            text-align: center;
        }}
        
        .summary-card h3 {{
            color: #7f8c8d;
            font-size: 14px;
            text-transform: uppercase;
            margin-bottom: 10px;
        }}
        
        .summary-card .value {{
            font-size: 32px;
            font-weight: bold;
        }}
        
        .passed {{ color: #27ae60; }}
        .failed {{ color: #e74c3c; }}
        .skipped {{ color: #f39c12; }}
        .total {{ color: #2c3e50; }}
        
        .results-section {{
            background: white;
            padding: 20px;
            border-radius: 8px;
            box-shadow: 0 2px 4px rgba(0,0,0,0.1);
        }}
        
        .results-section h2 {{
            margin-bottom: 15px;
            color: #2c3e50;
            border-bottom: 3px solid #3498db;
            padding-bottom: 10px;
        }}
        
        table {{
            width: 100%;
            border-collapse: collapse;
            margin-top: 15px;
            overflow-x: auto;
            display: block;
        }}
        
        table thead {{
            background-color: #ecf0f1;
            display: block;
        }}
        
        table tbody {{
            display: block;
            max-height: 600px;
            overflow-y: auto;
        }}
        
        table tr {{
            display: table;
            width: 100%;
            table-layout: fixed;
        }}
        
        table th {{
            padding: 12px;
            text-align: left;
            font-weight: 600;
            color: #2c3e50;
            border-bottom: 2px solid #bdc3c7;
            word-break: break-word;
        }}
        
        table td {{
            padding: 12px;
            border-bottom: 1px solid #ecf0f1;
            word-break: break-word;
        }}
        
        table tr:hover {{
            background-color: #f9f9f9;
        }}
        
        .status {{
            padding: 5px 10px;
            border-radius: 4px;
            font-weight: 600;
            display: inline-block;
        }}
        
        .status.PASSED {{
            background-color: #d4edda;
            color: #155724;
        }}
        
        .status.FAILED {{
            background-color: #f8d7da;
            color: #721c24;
        }}
        
        .status.SKIPPED {{
            background-color: #fff3cd;
            color: #856404;
        }}
        
        .error-message {{
            color: #e74c3c;
            font-size: 12px;
            margin-top: 5px;
            font-family: monospace;
            max-width: 300px;
            overflow-x: auto;
        }}
        
        .screenshot-link {{
            color: #3498db;
            text-decoration: none;
            font-weight: 500;
        }}
        
        .screenshot-link:hover {{
            text-decoration: underline;
        }}
        
        footer {{
            text-align: center;
            margin-top: 30px;
            padding: 20px;
            color: #7f8c8d;
            font-size: 12px;
        }}
    </style>
</head>
<body>
    <div class="container">
        <header>
            <h1>Test Execution Report</h1>
            <p>Report Name: <strong>{self.report_name}</strong></p>
            <p>Generated: <strong>{self.end_time.strftime('%Y-%m-%d %H:%M:%S')}</strong></p>
            <p>Total Duration: <strong>{total_duration:.2f}s</strong></p>
        </header>
        
        <div class="summary">
            <div class="summary-card">
                <h3>Total Tests</h3>
                <div class="value total">{total}</div>
            </div>
            <div class="summary-card">
                <h3>Passed</h3>
                <div class="value passed">{passed}</div>
            </div>
            <div class="summary-card">
                <h3>Failed</h3>
                <div class="value failed">{failed}</div>
            </div>
            <div class="summary-card">
                <h3>Skipped</h3>
                <div class="value skipped">{skipped}</div>
            </div>
        </div>
        
        <div class="results-section">
            <h2>Test Results Details</h2>
            <table>
                <thead>
                    <tr>
                        <th>Test name</th>
                        <th>Browser</th>
                        <th>Browser version</th>
                        <th>Status</th>
                        <th>Duration (s)</th>
                        <th>Error</th>
                        <th>Timestamp</th>
                    </tr>
                </thead>
                <tbody>
"""
        
        # Add test results to table
        for result in self.test_results:
            status_class = result["status"]
            duration = result["duration"]
            error_info = result["error_message"]
            
            if result["screenshot"]:
                screenshot_filename = os.path.basename(result["screenshot"])
                error_info += f' <a href="{result["screenshot"]}" class="screenshot-link" target="_blank">📸 Screenshot</a>'
            
            html_content += f"""
                    <tr>
                        <td>{result["test_name"]}</td>
                        <td>{result["browser"]}</td>
                        <td>{result["browser_version"]}</td>
                        <td><span class="status {status_class}">{status_class}</span></td>
                        <td>{duration:.3f}</td>
                        <td><div class="error-message">{error_info}</div></td>
                        <td>{result["timestamp"]}</td>
                    </tr>
"""
        
        html_content += """
                </tbody>
            </table>
        </div>
        
        <footer>
            <p>This report was auto-generated by the Test Report Generator</p>
        </footer>
    </div>
</body>
</html>
"""
        
        # Save HTML report
        report_file = os.path.join(self.report_dir, f"{self.report_name}.html")
        with open(report_file, "w") as f:
            f.write(html_content)
        
        print(f"✓ Report generated: {report_file}")
        return report_file

    def generate_json_report(self) -> str:
        """
        Generate a JSON report file.
        
        Returns:
            Path to the generated JSON report
        """
        self.end_time = datetime.now()
        total_duration = (self.end_time - self.start_time).total_seconds()
        
        passed = sum(1 for r in self.test_results if r["status"] == "PASSED")
        failed = sum(1 for r in self.test_results if r["status"] == "FAILED")
        skipped = sum(1 for r in self.test_results if r["status"] == "SKIPPED")
        
        report_data = {
            "report_name": self.report_name,
            "start_time": self.start_time.isoformat(),
            "end_time": self.end_time.isoformat(),
            "total_duration": total_duration,
            "summary": {
                "total": len(self.test_results),
                "passed": passed,
                "failed": failed,
                "skipped": skipped
            },
            "results": self.test_results
        }
        
        report_file = os.path.join(self.report_dir, f"{self.report_name}.json")
        with open(report_file, "w") as f:
            json.dump(report_data, f, indent=4)
        
        print(f"✓ JSON Report generated: {report_file}")
        return report_file
