from InquirerPy import inquirer
from InquirerPy.utils import get_style
from rich import box
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()


def display_table(name_pkgs: list[str]) -> None:

    table = Table(
        title="[bold #909fff]󰚰 Updates Summary[/]",
        box=box.ROUNDED,
        show_lines=True,
        expand=True,
        style="#909fff",
        header_style="bold",
    )
    table.add_column("[bold #02ffaa][/]", max_width=-1, style="#02ffaa")
    table.add_column(
        "[bold #02ffff] Packages[/]", justify="left", no_wrap=True, style="#ffaa0f"
    )

    for idx, pkg in enumerate(name_pkgs, 1):
        table.add_row(str(idx), f" {pkg}")

    console.print(table)


def display_panel(title: str, text: str) -> None:

    panel = Panel(
        text,
        title=title,
        border_style="bold #02ffff",
        expand=False,
        box=box.ROUNDED,
        padding=(0, 1),
    )
    console.print(panel)


def user_select(message: str) -> str:
    theme = get_style(
        {
            "answer": "#00FF00 bold",
            "question": "#00FF00 bold",
            "answered_question": "#aaaaa0 bold",
        },
        style_override=False,
    )

    return inquirer.select(
        message=message,
        choices=["Yes", "No"],
        default="No",
        qmark="",
        amark="",
        show_cursor=False,
        style=theme,
    ).execute()
