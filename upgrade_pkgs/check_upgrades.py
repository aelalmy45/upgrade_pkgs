import re

from rich.console import Console

from .display_data import display_panel, display_table
from .process import C_LOCALE_ENV, run_process

console = Console()


def refresh_package_lists() -> str | None:
    proc_update = run_process(
        ["pkg", "update"],
        timeout=100,
        env=C_LOCALE_ENV,
    )

    if proc_update is None:
        console.print("[red]󰛉 Update process failed.[/]")
        return None

    elif proc_update.returncode == 0:
        proc_upgrade = run_process(
            ["pkg", "upgrade"],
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
    else:
        console.print(
            "[red]󰛉 The update process is incomplete (make sure you are connected to the network).[/]"
        )
        return None


def parse_upgrade_output(output: str | None) -> tuple | None:
    if not output or not output.strip():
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

    disk_space = re.search(
        r"After this operation,\s*(\d+(?:\.\d+)?)\s*"
        r"([A-Za-z]+)\s+(?:of additional |of )?"
        r"disk space will be (freed|used)\.",
        output,
    )

    versions = list(
        re.finditer(
            r"\S+/(\S+)\s+(\S+)\s+(\S+)\s+\[upgradable from:\s+(\S+)\]",
            output,
        )
    )

    if not end:
        console.print(
            "[yellow] No upgrade summary found "
            "(the package manager output may be empty or localized).[/]"
        )
        return None

    if end.group(1) == "0":
        console.print("[bold green]  All packages are up to date.[/]")
        return None

    if not start:
        console.print("[yellow] No package list found.[/]")
        return None

    if not size:
        console.print("[yellow] Download size not found.[/]")
        return None

    if not disk_space:
        console.print("[yellow] Disk Space required not found.[/]")
        return None

    packages_section = output[start.end() : end.start()]

    packages = packages_section.split()

    version = []
    for v in versions:
        version.append((v.group(4), v.group(2)))

    if not packages or not version or len(packages) != len(version):
        console.print(
            "[yellow] Could not match package names to their versions "
            "(the package manager output format may have changed).[/]"
        )
        return None

    pkgs_data = list(zip(packages, version))

    return (
        pkgs_data,
        size.group(1),
        size.group(2),
        disk_space.group(1),
        disk_space.group(2),
        disk_space.group(3),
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

    (
        packages,
        size,
        size_capacity,
        disk,
        disk_capacity,
        disk_status,
    ) = result

    view_upgrade_data: str = f"""[#afffaf]󱧘 Packages:[/] [bold #00FF00]{len(packages)}[/]
[#afffaf] Download Size:[/] [bold #00FF00]{size} {size_capacity.upper()}[/]
[#afffaf]󱁌 Disk Space:[/] [bold #00FF00]{disk} {disk_capacity.upper()} {disk_status}[/]"""

    display_table(packages)
    display_panel(" Upgrade Overview", view_upgrade_data)

    return True
