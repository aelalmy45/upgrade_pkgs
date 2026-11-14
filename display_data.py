from rich import box
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()


def display_table(name_pkgs: list[str]) -> None:

    taple = Table(
        title="[bold #909fff]󰚰 Updates Summary[/]",
        box=box.ROUNDED,
        show_lines=True,
        expand=True,
        style="#909fff",
    )
    taple.add_column("[bold #02ffaa][/]", max_width=-1, style="#02ffaa")
    taple.add_column(
        "[bold #02ffff] Packages[/]", justify="full", no_wrap=True, style="#ffaa0f"
    )

    for idx, pkg in enumerate(name_pkgs, 1):
        taple.add_row(str(idx), f" {pkg}")

    console.print(taple)


def display_panel(title: str, text: str) -> None:

    panel = Panel(text, title=title, border_style="bold #02ffff", expand=False)
    console.print(panel)
