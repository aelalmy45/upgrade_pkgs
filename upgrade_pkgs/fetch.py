from rich.console import Console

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
