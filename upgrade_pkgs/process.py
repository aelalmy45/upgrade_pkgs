import os
import subprocess as sp

# Force the C locale for package-manager commands so their output keeps the
# English format the parser expects, regardless of the system language.
C_LOCALE_ENV = {**os.environ, "LC_ALL": "C"}


def run_process(
    cmd: list[str],
    inp: str | None = None,
    timeout: float | None = None,
    env: dict | None = None,
) -> sp.CompletedProcess[str] | None:
    """Run a command, returning None instead of raising on timeout/OS errors."""
    try:
        return sp.run(
            cmd,
            input=inp,
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
            env=env,
        )

    except (sp.TimeoutExpired, OSError):
        return None
