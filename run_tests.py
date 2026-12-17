"""
File: run_tests.py
Purpose: Run all tests across multiple browsers in parallel.
Usage: 
    python run_tests.py                    # Run all browsers, parallel
    python run_tests.py sequential         # Run all browsers, sequential
    python run_tests.py chromium           # Run only chromium
    python run_tests.py firefox            # Run only firefox
    python run_tests.py webkit             # Run only webkit
"""

import subprocess
import sys
import os
from datetime import datetime
from pathlib import Path


# Use the project's virtualenv pytest
VENV_PYTEST = Path(__file__).parent / ".venv" / "bin" / "pytest"
if not VENV_PYTEST.exists():
    VENV_PYTEST = "pytest"


def run_tests_with_summary(mode="parallel"):
    """Run all tests and generate a summary report."""
    
    print("=" * 80)
    print("🚀 LOGIN PAGE MULTI-BROWSER TEST EXECUTION".center(80))
    print("=" * 80)
    print()
    
    # Print test environment info
    print("📋 Test Environment:")
    print(f"   Timestamp: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print(f"   Python: {sys.version.split()[0]}")
    print(f"   Working Directory: {os.getcwd()}")
    print()
    
    # Determine pytest command based on mode
    if mode == "parallel":
        print("🌐 Execution Mode: PARALLEL (all 3 browsers at once)")
        print("   Browsers: Chromium, Firefox, WebKit")
        print("   Workers: auto (using all available CPU cores)")
        print()
        cmd = [str(VENV_PYTEST), "tests/test_admin_login.py", "-v", "-n", "auto"]
    elif mode == "sequential":
        print("🌐 Execution Mode: SEQUENTIAL (chromium → firefox → webkit)")
        print("   This is slower but easier to debug")
        print()
        cmd = [str(VENV_PYTEST), "tests/test_admin_login.py", "-v"]
    elif mode == "chromium":
        print("🌐 Execution Mode: CHROMIUM ONLY")
        print()
        cmd = [str(VENV_PYTEST), "tests/test_admin_login.py", "-v", "-m", "chromium"]
    elif mode == "firefox":
        print("🌐 Execution Mode: FIREFOX ONLY")
        print()
        cmd = [str(VENV_PYTEST), "tests/test_admin_login.py", "-v", "-m", "firefox"]
    elif mode == "webkit":
        print("🌐 Execution Mode: WEBKIT ONLY")
        print()
        cmd = [str(VENV_PYTEST), "tests/test_admin_login.py", "-v", "-m", "webkit"]
    else:
        print(f"❌ Unknown mode: {mode}")
        print("   Use: parallel, sequential, chromium, firefox, or webkit")
        return 1
    
    # Run pytest with the determined command
    print("🏃 Running Tests...")
    print("-" * 80)
    
    try:
        result = subprocess.run(cmd, capture_output=False)
        
        # Check if tests passed
        if result.returncode == 0:
            print()
            print("=" * 80)
            print("✅ ALL TESTS PASSED!".center(80))
            print("=" * 80)
        else:
            print()
            print("=" * 80)
            print("❌ SOME TESTS FAILED".center(80))
            print("=" * 80)
        
        # Print report location
        print()
        print("📊 Reports Generated:")
        
        reports_dir = Path("reports")
        if reports_dir.exists():
            # Find latest HTML report
            html_reports = sorted(
                reports_dir.glob("LoginPageTests_*.html"),
                key=lambda p: p.stat().st_ctime,
                reverse=True
            )
            
            # Find latest JSON report
            json_reports = sorted(
                reports_dir.glob("LoginPageTests_*.json"),
                key=lambda p: p.stat().st_ctime,
                reverse=True
            )
            
            if html_reports:
                latest_html = html_reports[0]
                print(f"   📄 HTML Report: {latest_html}")
                print(f"      Open in browser: file://{latest_html.absolute()}")
            
            if json_reports:
                latest_json = json_reports[0]
                print(f"   📊 JSON Report: {latest_json}")
            
            # Check for screenshots
            screenshots_dir = reports_dir / "screenshots"
            if screenshots_dir.exists():
                screenshots = list(screenshots_dir.glob("*.png"))
                if screenshots:
                    print(f"   📸 Screenshots: {len(screenshots)} captured")
        
        print()
        print("=" * 80)
        print()
        
        # Print helpful tips
        if mode == "parallel":
            print("💡 Tips:")
            print("   • Tests ran in parallel for faster execution")
            print("   • Each test was executed on Chromium, Firefox, and WebKit")
            print("   • To run sequentially (easier debugging): python run_tests.py sequential")
            print("   • To run specific browser only: python run_tests.py chromium")
            print()
        
        return result.returncode
        
    except FileNotFoundError:
        print("❌ Error: pytest not found. Please install dependencies:")
        print("   pip install -r requirements.txt")
        return 1
    except Exception as e:
        print(f"❌ Error running tests: {e}")
        return 1


if __name__ == "__main__":
    # Get mode from command line argument
    mode = sys.argv[1] if len(sys.argv) > 1 else "parallel"
    
    # Validate mode
    valid_modes = ["parallel", "sequential", "chromium", "firefox", "webkit"]
    if mode not in valid_modes:
        print(f"❌ Invalid mode: {mode}")
        print(f"   Valid modes: {', '.join(valid_modes)}")
        sys.exit(1)
    
    exit_code = run_tests_with_summary(mode)
    sys.exit(exit_code)

