"""Module entry point for `python -m grok_framework`."""

from __future__ import annotations

import sys

from grok_framework.cli import main

if __name__ == "__main__":
    sys.exit(main())
