#!/usr/bin/env python3
"""Backwards-compatible launcher for running from a source checkout.

Prefer the installed `upgrade-pkgs` command (pip/pipx install); this script
just forwards to the same entry point.
"""

import sys

from upgrade_pkgs.cli import main

if __name__ == "__main__":
    sys.exit(main())
