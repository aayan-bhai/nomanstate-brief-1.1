#!/usr/bin/env python3

import re
import shutil
import subprocess
import sys


def check_python():
    version = sys.version.split()[0]

    if sys.version_info.major >= 3:
        print(f"[PASS] Python: {version}")
        return True

    print("[FAIL] Python 3 is required.")
    return False


def check_git():
    git_path = shutil.which("git")

    if not git_path:
        print("[FAIL] Git not found. Install Git.")
        return False

    result = subprocess.run(
        ["git", "--version"],
        capture_output=True,
        text=True
    )

    if result.returncode == 0:
        print(f"[PASS] {result.stdout.strip()}")
        return True

    print("[FAIL] Git could not execute.")
    return False


def check_frankenreview():
    fr_path = shutil.which("fr")

    if not fr_path:
        print("[FAIL] FrankenReview CLI not found.")
        print("Install: python -m pip install 'frankenreview>=12,<13'")
        return False

    try:
        result = subprocess.run(
            ["fr", "--version"],
            capture_output=True,
            text=True,
            timeout=15
        )

        output = (result.stdout + result.stderr).strip()

        if result.returncode != 0:
            print("[FAIL] FrankenReview version command failed.")
            return False

        match = re.search(r"\b(\d+)\.(\d+)(?:\.(\d+))?", output)

        if not match:
            print("[FAIL] Could not identify FrankenReview version.")
            print(f"Output: {output}")
            return False

        major = int(match.group(1))
        minor = int(match.group(2))
        patch = int(match.group(3) or 0)

        version = (major, minor, patch)

        if (12, 0, 0) <= version < (13, 0, 0):
            print(f"[PASS] FrankenReview: {output}")
            return True

        print(f"[FAIL] Unsupported FrankenReview version: {output}")
        print("Required version: >=12,<13")
        return False

    except subprocess.TimeoutExpired:
        print("[FAIL] FrankenReview version check timed out.")
        return False


def main():
    print("Nomanstate Brief 1.1 - Environment Verification")
    print("=" * 50)

    results = [
        check_python(),
        check_git(),
        check_frankenreview()
    ]

    print("=" * 50)

    if all(results):
        print("RESULT: ALL CHECKS PASSED")
        return 0

    print("RESULT: VERIFICATION FAILED")
    return 1


if __name__ == "__main__":
    sys.exit(main())
