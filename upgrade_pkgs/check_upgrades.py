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

    view_upgrade_data: str = f"""[#afffaf]󱧘 Packages:[/] [bold #00FF00]{len(result.packages)}[/]
[#afffaf] Download Size:[/] [bold #00FF00]{result.download_size} {result.download_unit.upper()}[/]
[#afffaf]󱁌 Disk Space:[/] [bold #00FF00]{result.disk_size} {result.disk_unit.upper()} {result.disk_status}[/]"""

    display_table(result.packages)
    display_panel(" Upgrade Overview", view_upgrade_data)

    return True
