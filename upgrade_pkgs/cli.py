import argparse
import sys

from rich.console import Console

from . import __version__
from .check_upgrades import check_for_upgrades
from .display_data import user_select
from .errors import UpgradeCheckError
from .process import C_LOCALE_ENV, run_process

console = Console()

UPGRADE_TIMEOUT = 1800


def execute_upgrade() -> bool:
    proc = run_process(
        ["apt", "full-upgrade", "-y"], timeout=UPGRADE_TIMEOUT, env=C_LOCALE_ENV
    )

    if proc is None:
        console.print("[red]󰛉 Process execution failed.[/]")
        return False

    if proc.returncode != 0:
        console.print(
            f"[red]󰛉 The upgrade failed (apt exited with status {proc.returncode}).[/]"
        )
        return False

    return True


def run(assume_yes: bool = False) -> int:
    try:
        found_upgrades = check_for_upgrades()
    except UpgradeCheckError as e:
        console.print(f"[red]󰛉 {e}[/]")
        return 1

    if not found_upgrades:
        return 0

    if not assume_yes:
        choice = user_select("\nProceed with package upgrades? [Yes/No]:")
        if choice != "Yes":
            console.print("[bold red]\n󰜺 Upgrade cancelled by user.[/]")
            return 0

    with console.status(
        "[bold green]Starting the upgrade process...[/]",
        spinner="bouncingBall",
        spinner_style="bold blue",
    ):
        upgraded = execute_upgrade()

    if not upgraded:
        return 1

    console.clear()
    console.print("[bold green]󰸞 Upgrade successful![/]")
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="upgrade-pkgs",
        description=(
            "Interactive package-upgrade assistant for Termux: previews "
            "pending upgrades and installs them after confirmation."
        ),
    )
    parser.add_argument(
        "-y",
        "--yes",
        action="store_true",
        help="skip the confirmation prompt and upgrade without asking",
    )
    parser.add_argument(
        "--version",
        action="version",
        version=f"%(prog)s {__version__}",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    args = build_parser().parse_args(argv)
    try:
        return run(assume_yes=args.yes)
    except (KeyboardInterrupt, EOFError):
        console.print("[bold red]\n󰿅 Exit![/]")
        return 130


if __name__ == "__main__":
    sys.exit(main())
