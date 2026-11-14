import subprocess as sp


def run_process(
    cmd: list[str],
    inp: str | None = None,
    timeout: float | None = None,
) -> sp.CompletedProcess[str] | None:

    try:
        return sp.run(
            cmd,
            input=inp,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
        )

    except (sp.TimeoutExpired, OSError):
        return None
