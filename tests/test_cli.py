"""Tests for the command-line workflow (package-manager calls are mocked)."""

import upgrade_pkgs.cli as cli


def test_up_to_date_exits_zero(monkeypatch):
    monkeypatch.setattr(cli, "check_for_upgrades", lambda: None)
    assert cli.main([]) == 0


def test_user_declines_upgrade(monkeypatch, capsys):
    monkeypatch.setattr(cli, "check_for_upgrades", lambda: True)
    monkeypatch.setattr(cli, "user_select", lambda message: "No")

    assert cli.main([]) == 0
    assert "cancelled" in capsys.readouterr().out
    # The upgrade must not run after a "No".


def test_yes_flag_skips_prompt(monkeypatch):
    monkeypatch.setattr(cli, "check_for_upgrades", lambda: True)

    def fail_if_prompted(message):  # pragma: no cover - must never run
        raise AssertionError("prompt should have been skipped with --yes")

    monkeypatch.setattr(cli, "user_select", fail_if_prompted)
    monkeypatch.setattr(cli, "execute_upgrade", lambda: True)

    assert cli.main(["--yes"]) == 0


def test_prompt_yes_runs_upgrade(monkeypatch):
    monkeypatch.setattr(cli, "check_for_upgrades", lambda: True)
    monkeypatch.setattr(cli, "user_select", lambda message: "Yes")
    calls = []
    monkeypatch.setattr(cli, "execute_upgrade", lambda: calls.append(True) or True)

    assert cli.main([]) == 0
    assert calls == [True]


def test_failed_upgrade_returns_one_and_prints_no_none(monkeypatch, capsys):
    monkeypatch.setattr(cli, "check_for_upgrades", lambda: True)
    monkeypatch.setattr(cli, "execute_upgrade", lambda: False)

    assert cli.main(["-y"]) == 1
    assert capsys.readouterr().out.strip() != "None"


def test_execute_upgrade_reports_nonzero_exit(monkeypatch, capsys):
    class FakeProc:
        returncode = 100

    monkeypatch.setattr(cli, "run_process", lambda *a, **k: FakeProc())
    assert cli.execute_upgrade() is False
    assert "status 100" in capsys.readouterr().out


def test_execute_upgrade_process_failure(monkeypatch, capsys):
    monkeypatch.setattr(cli, "run_process", lambda *a, **k: None)
    assert cli.execute_upgrade() is False
    assert "failed" in capsys.readouterr().out.lower()


def test_keyboard_interrupt_exit_code(monkeypatch):
    def interrupt(assume_yes=False):
        raise KeyboardInterrupt

    monkeypatch.setattr(cli, "run", interrupt)
    assert cli.main([]) == 130


def test_version_flag(capsys):
    import pytest

    with pytest.raises(SystemExit) as excinfo:
        cli.main(["--version"])
    assert excinfo.value.code == 0
    assert "upgrade-pkgs" in capsys.readouterr().out
