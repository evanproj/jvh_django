#!/usr/bin/env python
"""Run the information systems portal from the repository root."""
import os
import sys
from pathlib import Path


PROJECT_DIR = Path(__file__).resolve().parent / "teacher_information_system"
sys.path.insert(0, str(PROJECT_DIR))
os.environ.setdefault(
    "DJANGO_SETTINGS_MODULE",
    "teacher_information_system.settings",
)


def main():
    try:
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Activate the project's virtual environment "
            "and install its requirements."
        ) from exc
    execute_from_command_line(sys.argv)


if __name__ == "__main__":
    main()
