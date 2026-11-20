"""Tests for the subprocess helper."""

import sys

from upgrade_pkgs.process import C_LOCALE_ENV, run_process


def test_run_process_captures_output():
    proc = run_process([sys.executable, "-c", "print('hello')"])
    assert proc is not None
    assert proc.returncode == 0
    assert proc.stdout.strip() == "hello"


def test_run_process_missing_command_returns_none():
    assert run_process(["definitely-not-a-real-command-xyz"]) is None


def test_run_process_timeout_returns_none():
    assert (
        run_process([sys.executable, "-c", "import time; time.sleep(5)"], timeout=0.2)
        is None
    )


def test_run_process_nonzero_exit_is_returned():
    proc = run_process([sys.executable, "-c", "import sys; sys.exit(3)"])
    assert proc is not None
    assert proc.returncode == 3


def test_c_locale_env_forces_english():
    assert C_LOCALE_ENV["LC_ALL"] == "C"
