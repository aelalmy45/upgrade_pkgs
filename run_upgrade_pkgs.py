#!/usr/bin/env python3

import sys

from rich.console import Console

from check_upgrades import check_for_upgrades
from display_data import user_select
from process import run_process

console = Console()


def execute_upgrade() -> str | None:
    proc = run_process(["apt", "full-upgrade", "-y"])

    if proc is None:
        console.print("[red]Process execution failed.[/]")
        return None
    elif proc.returncode == 0:
        return proc.stdout
    else:
        console.print(f"[red]\nError: {proc.stderr}[/]")
        return None


def run() -> None:
    run_up_pkgs = check_for_upgrades()
    if run_up_pkgs is None:
        return

    while True:
        inp = user_select("\nProceed with package upgrades? [Yes/No]:")

        if inp == "Yes":
            with console.status(
                "[bold green]Starting the upgrade process...[/]",
                spinner="bouncingBall",
                spinner_style="bold blue",
            ):
                start_upgrade = execute_upgrade()

            if start_upgrade is None:
                console.print(start_upgrade)
                return

            console.clear()
            console.print("[bold green] Upgrade successful![/]")
            return

        elif inp == "No":
            console.print("[bold red]\n󰜺 Upgrade cancelled by user.[/]")
            return


if __name__ == "__main__":
    try:
        run()
    except (KeyboardInterrupt, EOFError):
        console.print("[bold red]\nExit![/]")
        sys.exit(130)
