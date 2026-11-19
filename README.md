# upgrade_pkgs

A small interactive package-upgrade assistant for **Termux**. It refreshes the package lists, previews the available upgrades, displays a summary of the packages and required disk/download space, and asks for confirmation before installing the upgrades.

The tool is designed to let you review the proposed changes before committing to a full upgrade.

![Screenshot from upgrade_pkgs](images/Screenshot1.jpg)
---

## Features

- Refreshes package metadata with `pkg update`.
- Checks pending upgrades by running `pkg upgrade` with a negative confirmation, so the check does not proceed with installation.
- Extracts and displays:
  - The packages that will be upgraded.
  - The number of packages.
  - The estimated download size.
  - The estimated disk-space change.
- Presents the package list in a formatted terminal table using [Rich](https://github.com/Textualize/rich).
- Uses an interactive **Yes / No** confirmation prompt powered by [InquirerPy](https://github.com/kazhala/InquirerPy).
- Runs `apt full-upgrade -y` only after the user selects **Yes**.

## Requirements

- Android with [Termux](https://termux.dev/) installed.
- Python **3.10 or newer**.
- The Termux `pkg` and `apt` commands available in `PATH`.
- The Python dependencies listed in `requirements.txt`.

## Installation

Clone the repository:

```bash
git clone https://github.com/aelalmy45/upgrade_pkgs.git
cd upgrade_pkgs
```

Install the dependencies:

```bash
python -m pip install -r requirements.txt
```

## Usage

Run the application from the project directory:

```bash
python run_upgrade_pkgs.py
```

The application will:

1. Run `pkg update` to refresh package lists.
2. Run `pkg upgrade` with `n` supplied as input to obtain the upgrade summary without accepting the upgrade.
3. Parse and display the packages and size information.
4. Ask whether you want to proceed.
5. If you choose **Yes**, execute:

   ```bash
   apt full-upgrade -y
   ```

   If you choose **No**, the upgrade is cancelled.

## Project structure

```text
upgrade_pkgs/
├── check_upgrades.py      # Refreshes package lists and parses upgrade information
├── display_data.py       # Renders the package table, summary panel, and confirmation prompt
├── process.py            # Shared subprocess execution helper
├── run_upgrade_pkgs.py   # Application entry point and upgrade workflow
└── requirements.txt      # Python dependencies
```

## Dependencies

| Package | Purpose |
|---|---|
| `rich` | Styled terminal output, tables, panels, and status indicators |
| `InquirerPy` | Interactive Yes / No confirmation prompt |

Install them with:

```bash
python -m pip install -r requirements.txt
```

## Important notes

- This project targets **Termux**; it relies on Termux's `pkg` command.
- Selecting **Yes** starts a real system package upgrade using `apt full-upgrade -y`. Review the displayed package list before confirming.
- The upgrade command uses `-y`, so `apt` will automatically answer yes to its confirmation prompts.
- The preview depends on the English output format produced by `pkg upgrade`. Changes in that output may prevent the parser from recognizing the package list or summary.
- A working network connection is required to refresh package metadata and download upgrades.

## License

No license file was included in the project archive. Until a license is added, the repository should be treated as having **no explicit open-source license**.
