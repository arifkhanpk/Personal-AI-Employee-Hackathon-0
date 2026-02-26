"""
Bronze Tier Verification Script

Run this script to verify all Bronze Tier components are in place.
"""

import sys
from pathlib import Path

# Colors for output
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"
RESET = "\033[0m"

def check(condition, message):
    """Check a condition and print result."""
    if condition:
        print(f"{GREEN}✓{RESET} {message}")
        return True
    else:
        print(f"{RED}✗{RESET} {message}")
        return False

def main():
    """Run all verification checks."""
    print("=" * 60)
    print("AI Employee Vault - Bronze Tier Verification")
    print("=" * 60)
    print()

    # Get vault path
    vault_path = Path(__file__).parent
    scripts_path = vault_path / "scripts"

    all_passed = True

    # Check folder structure
    print("Folder Structure:")
    folders = [
        "Inbox",
        "Needs_Action",
        "Done",
        "Plans",
        "Logs",
        "Pending_Approval",
        "Approved",
        "Rejected",
        "Drop"
    ]
    for folder in folders:
        all_passed &= check((vault_path / folder).exists(), f"/{folder} folder exists")
    print()

    # Check required files
    print("Required Files:")
    files = [
        "Dashboard.md",
        "Company_Handbook.md",
        "Business_Goals.md",
        "README.md"
    ]
    for file in files:
        all_passed &= check((vault_path / file).exists(), f"{file} exists")
    print()

    # Check scripts
    print("Scripts:")
    scripts = [
        "base_watcher.py",
        "filesystem_watcher.py",
        "orchestrator.py",
        "requirements.txt"
    ]
    for script in scripts:
        all_passed &= check((scripts_path / script).exists(), f"{script} exists")
    print()

    # Check skills
    print("Agent Skills:")
    skills = [
        "skills/process-needs-action.md"
    ]
    for skill in skills:
        all_passed &= check((vault_path / skill).exists(), f"{skill} exists")
    print()

    # Try Python imports
    print("Python Dependencies:")
    try:
        import watchdog
        print(f"{GREEN}✓{RESET} watchdog installed (v{watchdog.__version__})")
    except ImportError:
        print(f"{RED}✗{RESET} watchdog not installed - run: pip install -r scripts/requirements.txt")
        all_passed = False
    print()

    # Check Claude Code
    print("Claude Code:")
    try:
        import subprocess
        result = subprocess.run(['claude', '--version'], capture_output=True, text=True, timeout=10)
        if result.returncode == 0:
            print(f"{GREEN}✓{RESET} Claude Code installed: {result.stdout.strip()}")
        else:
            print(f"{RED}✗{RESET} Claude Code not working")
            all_passed = False
    except FileNotFoundError:
        print(f"{RED}✗{RESET} Claude Code not found - run: npm install -g @anthropic/claude-code")
        all_passed = False
    except Exception as e:
        print(f"{RED}✗{RESET} Error checking Claude Code: {e}")
        all_passed = False
    print()

    # Summary
    print("=" * 60)
    if all_passed:
        print(f"{GREEN}All Bronze Tier requirements met!{RESET}")
        print()
        print("Next steps:")
        print("1. Start the file watcher: python scripts/filesystem_watcher.py")
        print("2. Run the orchestrator: python scripts/orchestrator.py")
        print("3. Drop a test file in the Drop/ folder")
    else:
        print(f"{YELLOW}Some requirements are missing. Please review above.{RESET}")
    print("=" * 60)

    return 0 if all_passed else 1

if __name__ == '__main__':
    sys.exit(main())
