#!/usr/bin/env python3
"""Smoke-check that the development environment and repository are healthy."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    checks: list[tuple[str, bool, str]] = []

    readme = REPO_ROOT / "README.md"
    checks.append(
        (
            "README.md exists",
            readme.is_file(),
            str(readme),
        )
    )

    if readme.is_file():
        title = readme.read_text(encoding="utf-8").splitlines()[0]
        checks.append(
            (
                "README title is 'wanzhuo'",
                title.strip() == "# wanzhuo",
                repr(title),
            )
        )

    license_file = REPO_ROOT / "LICENSE"
    checks.append(
        (
            "LICENSE exists",
            license_file.is_file(),
            str(license_file),
        )
    )

    result = subprocess.run(
        ["git", "rev-parse", "--is-inside-work-tree"],
        cwd=REPO_ROOT,
        capture_output=True,
        text=True,
        check=True,
    )
    checks.append(
        (
            "git repository valid",
            result.stdout.strip() == "true",
            result.stdout.strip(),
        )
    )

    version = subprocess.run(
        [sys.executable, "--version"],
        capture_output=True,
        text=True,
        check=True,
    )
    checks.append(
        (
            "Python interpreter available",
            version.returncode == 0,
            version.stdout.strip() or version.stderr.strip(),
        )
    )

    failed = [name for name, ok, _ in checks if not ok]
    for name, ok, detail in checks:
        status = "PASS" if ok else "FAIL"
        print(f"[{status}] {name}: {detail}")

    if failed:
        print(f"\n{len(failed)} check(s) failed.", file=sys.stderr)
        return 1

    print("\nAll environment checks passed.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
