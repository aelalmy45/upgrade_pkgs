import time
from pathlib import Path

from .errors import UpgradeCheckError
from .process import C_LOCALE_ENV, run_process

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


def update_package_lists() -> None:
    if not needs_update():
        return

    proc_update = run_process(
        ["pkg", "update"],
        timeout=100,
        env=C_LOCALE_ENV,
    )

    if proc_update is None or proc_update.returncode != 0:
        raise UpgradeCheckError(
            "The update process is incomplete (make sure you are connected to the network)."
        )

    mark_updated()


def refresh_package_lists() -> str:
    update_package_lists()

    proc_upgrade = run_process(
        ["apt", "full-upgrade"],
        inp="n\n",
        timeout=100,
        env=C_LOCALE_ENV,
    )
    if proc_upgrade is None:
        raise UpgradeCheckError("Upgrade process failed.")

    proc_apt_list = run_process(
        ["apt", "list", "--upgradable"],
        env=C_LOCALE_ENV,
    )
    if proc_apt_list is None:
        raise UpgradeCheckError("apt list Upgradable failed.")

    return proc_upgrade.stdout + proc_apt_list.stdout
