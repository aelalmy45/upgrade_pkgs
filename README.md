# upgrade_pkgs

[![CI](https://github.com/aelalmy45/upgrade_pkgs/actions/workflows/ci.yml/badge.svg)](https://github.com/aelalmy45/upgrade_pkgs/actions/workflows/ci.yml)

A small interactive package-upgrade assistant for **Termux**. It refreshes the package lists, previews the available upgrades in a formatted table with the download size and disk-space impact, and asks for confirmation before installing anything.

The tool is designed to let you review the proposed changes before committing to a full upgrade.

## Screenshots

| Upgrade summary and overview | Interactive confirmation prompt |
| :---: | :---: |
| ![Updates summary, upgrade overview, and cancellation](images/Screenshot1.jpg) | ![Updates summary, upgrade overview, and the Yes/No selection prompt](images/Screenshot2.jpg) |

---

## Features

- Refreshes package metadata with `pkg update`.
- Checks pending upgrades by running `pkg upgrade` with a negative confirmation, so the check never installs anything.
- Extracts and displays:
  - The packages that will be upgraded, with old and new versions.
  - The number of packages.
  - The estimated download size.
  - The estimated disk-space change.
- Presents the package list in a formatted terminal table using [Rich](https://github.com/Textualize/rich).
- Interactive **Yes / No** confirmation powered by [InquirerPy](https://github.com/kazhala/InquirerPy), or a `--yes` flag for non-interactive runs.
- Runs package-manager commands with `LC_ALL=C`, so parsing works regardless of the system language.
- Runs `apt full-upgrade -y` only after confirmation.

## Requirements

- Android with [Termux](https://termux.dev/) installed.
- Python **3.10 or newer** (`pkg install python` in Termux).
- The Termux `pkg` and `apt` commands available in `PATH`.

## Installation

Install as a command with [pipx](https://pipx.pypa.io/) (recommended):

```bash
pipx install git+https://github.com/aelalmy45/upgrade_pkgs.git
```

Or with pip:

```bash
python -m pip install git+https://github.com/aelalmy45/upgrade_pkgs.git
```

## Usage

```bash
upgrade-pkgs
```

The application will:

1. Run `pkg update` to refresh package lists.
2. Run `pkg upgrade` with `n` supplied as input to obtain the upgrade summary without accepting the upgrade.
3. Parse and display the packages, versions, and size information.
4. Ask whether you want to proceed.
5. If you choose **Yes**, execute `apt full-upgrade -y`. If you choose **No**, the upgrade is cancelled.

### Non-interactive mode

Skip the confirmation prompt and upgrade immediately when upgrades are available:

```bash
upgrade-pkgs --yes
```

Useful for scripts and scheduled runs. Other options:

```text
-y, --yes   skip the confirmation prompt
--version   print the installed version
-h, --help  show the help text
```

### Running from a source checkout

```bash
git clone https://github.com/aelalmy45/upgrade_pkgs.git
cd upgrade_pkgs
python -m pip install -r requirements.txt
python run_upgrade_pkgs.py
```

## Development

```bash
git clone https://github.com/aelalmy45/upgrade_pkgs.git
cd upgrade_pkgs
python -m pip install -e ".[dev]"
pytest
```

The test suite covers the apt output parser (typical, empty, localized, and malformed outputs), the subprocess helper, and the CLI workflow with the package manager mocked out. Tests run in CI on Python 3.10-3.13 for every push and pull request.

## Project structure

```text
upgrade_pkgs/
├── upgrade_pkgs/
│   ├── __init__.py         # Package version
│   ├── check_upgrades.py   # Refreshes package lists and parses upgrade information
│   ├── cli.py              # Command-line entry point and upgrade workflow
│   ├── display_data.py     # Renders the package table, summary panel, and confirmation prompt
│   └── process.py          # Shared subprocess execution helper
├── tests/                  # pytest suite
├── .github/workflows/      # CI (pytest on Python 3.10-3.13)
├── run_upgrade_pkgs.py     # Launcher for running from a source checkout
├── pyproject.toml          # Packaging metadata (pip/pipx install)
└── requirements.txt        # Runtime dependencies (source-checkout installs)
```

## Important notes

- This project targets **Termux**; it relies on Termux's `pkg` command.
- Selecting **Yes** (or passing `--yes`) starts a real system package upgrade using `apt full-upgrade -y`. Review the displayed package list before confirming.
- The package manager runs with `LC_ALL=C` so its output is parsed in English; if the Termux/apt output format itself changes, the parser reports what it could not find instead of failing silently.

## License

No license file is included yet. Until one is added, the repository should be treated as having **no explicit open-source license**.
