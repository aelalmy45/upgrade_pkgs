from rich.console import Console

from .display_data import display_panel, display_table
from .fetch import refresh_package_lists
from .parser import parse_upgrade_output

console = Console()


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
