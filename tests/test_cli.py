import subprocess
import sys

import pytest

from osu_cursor import __main__, gnome
from test_skin import desktop, osk, png  # noqa: F401  (desktop is a fixture)


@pytest.mark.parametrize(
    "failure, reason",
    [
        (FileNotFoundError(2, "No such file or directory", "gsettings"), "gsettings"),
        (subprocess.CalledProcessError(1, ["gsettings"], stderr="No schemas installed\n"), "No schemas installed"),
        (subprocess.CalledProcessError(1, ["gsettings"]), "gsettings"),
    ],
)
def test_a_failing_desktop_command_is_reported_in_one_line(monkeypatch, capsys, failure, reason):
    def reset():
        raise failure

    monkeypatch.setattr(gnome, "reset", reset)
    monkeypatch.setattr(sys, "argv", ["cursor-for-osu", "reset"])

    assert __main__.main() == 1
    error = capsys.readouterr().err
    assert error.startswith("Unexpected error: ") and reason in error
    assert error.count("\n") == 1


@pytest.fixture
def cli(tmp_path, desktop, monkeypatch, capsys):  # noqa: F811
    monkeypatch.setattr(gnome, "trail_problem", lambda: None)
    monkeypatch.chdir(tmp_path)

    def run(*arguments):
        monkeypatch.setattr(sys, "argv", ["cursor-for-osu", *map(str, arguments)])
        code = __main__.main()
        captured = capsys.readouterr()
        return code, captured.out + captured.err

    return run


def skin(tmp_path, name, colour, file=None):
    ini = f"[General]\nName: {name}\nAuthor: someone".encode()
    return osk(tmp_path, {"cursor.png": png(colour=colour), "skin.ini": ini}, file or f"{name}.osk")


RED, GREEN, BLUE = (255, 0, 0, 255), (0, 255, 0, 255), (0, 0, 255, 255)


def test_skins_are_managed_without_the_window(tmp_path, cli, desktop):  # noqa: F811
    assert cli("list") == (0, "The skin list is empty.\n")
    assert cli("add", skin(tmp_path, "Red dot", RED)) == (0, "Skin added to the list\n")
    assert cli("add", tmp_path / "Red dot.osk") == (1, "This skin is already in the list.\n")
    assert cli("add", skin(tmp_path, "Green dot", GREEN), tmp_path / "missing.osk")[1] == (
        "Skins added: 1, skipped: 1\n")

    assert cli("apply", "red DOT", "--size", "1.5")[0] == 0
    assert desktop["cursor-theme"].startswith("osu-cursor-")
    assert cli("size") == (0, "Size: 1.50\n")
    assert cli("list") == (0, "  Green dot (someone)\n* Red dot (someone)\n")
    assert cli("apply", "green")[0] == 0  # a piece only one name has
    assert gnome.current_skin() == "Green dot"

    assert cli("rename", "Green dot", "Lime")[0] == 0
    assert cli("remove", "red") == (1, "There is no skin called “red” in the list.\n")
    assert cli("remove", "Red dot") == (0, "Skin removed\n")
    assert cli("list") == (0, "* Lime (someone)\n")


def test_a_name_that_fits_several_skins_is_not_guessed(tmp_path, cli):
    cli("add", skin(tmp_path, "Dot", RED, "one.osk"), skin(tmp_path, "Dot", GREEN, "two.osk"),
        skin(tmp_path, "Dotted", BLUE, "three.osk"))
    # Skins that share a name are listed, and picked, by their folder.
    assert cli("apply", "dot") == (1, "More than one skin matches “dot”: one, two\n")
    assert cli("list")[1] == "  one (someone)\n  two (someone)\n  Dotted (someone)\n"
    assert cli("apply", "two")[0] == 0
    assert "* two" in cli("list")[1]
    assert cli("apply", "dott")[0] == 0


def test_apply_still_takes_files_and_folders(tmp_path, cli):
    file = skin(tmp_path, "Red dot", RED, "red.osk")
    assert cli("apply", file)[0] == 0
    assert cli("apply", "red.osk")[0] == 0
    assert cli("apply", "gone.osk") == (1, "gone.osk was not found.\n")
    assert cli("apply", "gone") == (1, "There is no skin called “gone” in the list.\n")


def test_trail_and_system_cursors_are_switched(cli):
    assert cli("trail") == (0, "Trail: on\n")
    assert cli("trail", "off") == (0, "Trail: off\n")
    assert not gnome.trail_enabled()
    assert cli("system-cursors") == (0, "Keep system cursors: off\n")
    assert cli("system-cursors", "on") == (0, "Keep system cursors: on\n")
    assert gnome.keep_system_cursors()


def test_exports_are_added(tmp_path, cli):
    assert cli("add", "--exports") == (1, "osu!lazer was not found on this computer.\n")
    gnome.exports_dir().mkdir(parents=True)
    assert cli("add", "--exports") == (0, "No new skins to add\n")
    skin(gnome.exports_dir(), "Red dot", RED)
    assert cli("add", "--exports") == (0, "Skins added: 1\n")
    with pytest.raises(SystemExit):
        cli("add")
