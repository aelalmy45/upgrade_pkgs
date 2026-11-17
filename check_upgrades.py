import re

from rich.console import Console

from display_data import display_panel, display_table
from process import run_process

console = Console()


def refresh_package_lists() -> str | None:
    proc_update = run_process(
        ["pkg", "update"],
        timeout=100,
    )

    if proc_update is None:
        console.print("[red]Update process failed.[/]")
        return None

    elif proc_update.returncode == 0:
        proc_upgrade = run_process(
            ["pkg", "upgrade"],
            inp="n\n",
            timeout=100,
        )
        if proc_upgrade is None:
            console.print("[red]Upgrade process failed.[/]")
            return None

        return proc_upgrade.stdout
    else:
        console.print(
            "[red]The update process is incomplete (make sure you are connected to the network).[/]"
        )
        return None


def parse_upgrade_output(output: str | None) -> tuple | None:
    if not output:
        return None

    start = re.search(
        r"The following packages will be upgraded:",
        output,
    )

    end = re.search(
        r"(\d+) upgraded, (\d+) newly installed, "
        r"(\d+) to remove and (\d+) not upgraded\.",
        output,
    )

    size = re.search(
        r"Need to get (\d+(?:\.\d+)?) ([A-Za-z]+) of archives\.",
        output,
    )

    if not end:
        console.print("[yellow]No upgrade summary found.[/]")
        return None

    if end.group(1) == "0":
        console.print("[bold green]All packages are up to date.[/]")
        return None

    if not start:
        console.print("[yellow]No package list found.[/]")
        return None

    if not size:
        console.print("[yellow]Download size not found.[/]")
        return None

    packages_section = output[start.end() : end.start()]

    packages = packages_section.split()

    return (
        packages,
        size.group(1),
        size.group(2),
    )


def check_for_upgrades() -> bool | None:
    with console.status(
        "[bold green]System update initiated. Checking for package upgrades...[/]",
        spinner="point",
    ):
        output = refresh_package_lists()

    if output is None:
        return None

    result = parse_upgrade_output(output)

    if result is None:
        return None

    packages, size, capacity = result

    display_table(packages)
    display_panel(
        " Download size",
        f"[#afffaf]Package upgrade size:[/] [bold #00FF00]{size} {capacity}[/]",
    )

    return True
