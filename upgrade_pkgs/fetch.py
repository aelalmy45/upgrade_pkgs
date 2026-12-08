import time
from pathlib import Path

from rich.console import Console

from .process import C_LOCALE_ENV, run_process

console = Console()

STAMP_FILE = Path.home() / ".cache" / "upgrade_pkgs" / "last_update"
DEFAULT_MAX_AGE = 6 * 60 * 60


def last_update_time() -> float:
    try:
        return float(STAMP_FILE.read_text())
    except (FileNotFoundError, ValueError):
        return 0.0


def mark_updated() -> None:
    STAMP_FILE.parent.mkdir(parents=True, exist_ok=True)
    STAMP_FILE.write_text(str(time.time()))


def needs_update() -> bool:
    return (time.time() - last_update_time()) > DEFAULT_MAX_AGE


def update_package_lists() -> bool:
    if not needs_update():
        return True

    proc_update = run_process(
        ["pkg", "update"],
        timeout=100,
        env=C_LOCALE_ENV,
    )

    if proc_update is None or proc_update.returncode != 0:
        console.print(
            "[red]󰛉 The update process is incomplete (make sure you are connected to the network).[/]"
        )
        return False

    mark_updated()
    return True


def refresh_package_lists() -> str | None:

    if not update_package_lists():
        return None

    proc_upgrade = run_process(
        ["apt", "full-upgrade"],
        inp="n\n",
        timeout=100,
        env=C_LOCALE_ENV,
    )
    if proc_upgrade is None:
        console.print("[red]󰛉 Upgrade process failed.[/]")
        return None

    proc_apt_list = run_process(
        ["apt", "list", "--upgradable"],
        env=C_LOCALE_ENV,
    )
    if proc_apt_list is None:
        console.print("[red]󰛉 apt list Upgradable failed.[/]")
        return None

    return proc_upgrade.stdout + proc_apt_list.stdout
