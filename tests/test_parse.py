"""Tests for parsing `pkg upgrade` + `apt list --upgradable` output."""

from upgrade_pkgs.parser import parse_upgrade_output

APT_UPGRADE_SECTION = """Reading package lists... Done
Building dependency tree... Done
Calculating upgrade... Done
The following packages will be upgraded:
  bash coreutils curl
3 upgraded, 0 newly installed, 0 to remove and 15 not upgraded.
Need to get 12.3 MB of archives.
After this operation, 1024 kB of additional disk space will be used.
Do you want to continue? [Y/n] n
Abort.
"""

APT_LIST_SECTION = """Listing... Done
bash/stable 5.2.15 aarch64 [upgradable from: 5.2.12]
coreutils/stable 9.4 aarch64 [upgradable from: 9.3]
curl/stable 8.5.0 aarch64 [upgradable from: 8.4.0]
"""

FULL_OUTPUT = APT_UPGRADE_SECTION + APT_LIST_SECTION


def test_parse_typical_upgrade_output():
    result = parse_upgrade_output(FULL_OUTPUT)

    assert result is not None
    assert result.packages == [
        ("bash", ("5.2.12", "5.2.15")),
        ("coreutils", ("9.3", "9.4")),
        ("curl", ("8.4.0", "8.5.0")),
    ]
    assert result.download_size == "12.3"
    assert result.download_unit == "MB"
    assert result.disk_size == "1024"
    assert result.disk_unit == "kB"
    assert result.disk_status == "used"


def test_parse_disk_space_freed():
    output = FULL_OUTPUT.replace(
        "1024 kB of additional disk space will be used.",
        "50.0 MB of disk space will be freed.",
    )
    result = parse_upgrade_output(output)

    assert result is not None
    assert result.disk_size == "50.0"
    assert result.disk_unit == "MB"
    assert result.disk_status == "freed"


def test_all_packages_up_to_date_returns_none(capsys):
    output = (
        "Reading package lists... Done\n"
        "0 upgraded, 0 newly installed, 0 to remove and 0 not upgraded.\n"
    )
    assert parse_upgrade_output(output) is None
    assert "up to date" in capsys.readouterr().out


def test_empty_and_missing_output_return_none():
    assert parse_upgrade_output(None) is None
    assert parse_upgrade_output("") is None
    assert parse_upgrade_output("   \n  ") is None


def test_missing_summary_returns_none(capsys):
    output = "The following packages will be upgraded:\n  bash\n"
    assert parse_upgrade_output(output) is None
    assert "No upgrade summary found" in capsys.readouterr().out


def test_localized_output_returns_none_gracefully(capsys):
    # A localized (non-English) apt output has none of the English markers.
    output = (
        "Paketlisten werden gelesen... Fertig\n"
        "3 aktualisiert, 0 neu installiert, 0 zu entfernen.\n"
    )
    assert parse_upgrade_output(output) is None
    assert "No upgrade summary found" in capsys.readouterr().out


def test_missing_download_size_returns_none(capsys):
    output = FULL_OUTPUT.replace("Need to get 12.3 MB of archives.\n", "")
    assert parse_upgrade_output(output) is None
    assert "Download size not found" in capsys.readouterr().out


def test_missing_disk_space_returns_none(capsys):
    output = FULL_OUTPUT.replace(
        "After this operation, 1024 kB of additional disk space will be used.\n",
        "",
    )
    assert parse_upgrade_output(output) is None
    assert "Disk Space required not found" in capsys.readouterr().out


def test_missing_version_lines_returns_none(capsys):
    # Upgrades exist but the `apt list --upgradable` section is missing.
    assert parse_upgrade_output(APT_UPGRADE_SECTION) is None
    assert "Could not match package names" in capsys.readouterr().out

