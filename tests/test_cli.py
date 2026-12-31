import subprocess
import sys

import pytest

from osu_cursor import __main__, gnome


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
