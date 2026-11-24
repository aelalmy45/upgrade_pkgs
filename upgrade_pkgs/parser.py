import re
from dataclasses import dataclass

from rich.console import Console

console = Console()


@dataclass
class UpgradeSummary:
    packages: list
    download_size: str
    download_unit: str
    disk_size: str
    disk_unit: str
    disk_status: str


def parse_upgrade_output(output: str | None) -> UpgradeSummary | None:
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

    return UpgradeSummary(
        packages=pkgs_data,
        download_size=size.group(1),
        download_unit=size.group(2),
        disk_size=disk_space.group(1),
        disk_unit=disk_space.group(2),
        disk_status=disk_space.group(3),
    )
