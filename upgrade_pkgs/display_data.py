from InquirerPy import inquirer
from InquirerPy.utils import get_style
from rich import box
from rich.console import Console
from rich.panel import Panel
from rich.table import Table

console = Console()


def display_table(name_pkgs: list[tuple[str, tuple[str, str]]]) -> None:

    table = Table(
        title="[bold #F2B45C]󰚰 Updates Summary[/]",
        box=box.ROUNDED,
        show_lines=True,
        expand=True,
        style="#4A4A6A",
        header_style="bold",
    )
    table.add_column(
        "[bold #5FD7D7] Packages[/]",
        justify="left",
        no_wrap=True,
        style="#E6E6E6 bold",
    )
    table.add_column("[bold #5FD7D7]󰏔 Version Old[/]", justify="left", style="#9A9A9A")
    table.add_column(
        "[bold #5FD7D7]󰏕 Version New[/]", justify="left", style="bold #5FD75F"
    )

    for pkg, (v_old, v_new) in name_pkgs:
        table.add_row(f" {pkg}", f"󰜮 {v_old}", f"󰜷 {v_new}")

    console.print(table)


def display_panel(title: str, text: str) -> None:

    panel = Panel(
        text,
        title=f"[bold #F2B45C]{title}[/]",
        border_style="#6A6A8A",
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
