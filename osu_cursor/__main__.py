"""Command line entry point. Without arguments it opens the window."""

from __future__ import annotations

import argparse
import os
import subprocess
import sys

from . import __version__, gnome
from .i18n import _
from .skin import SkinError


def _report(result: gnome.Result) -> None:
    print(_("Applied: {name} ({size} px)").format(name=result.skin_name, size=result.size_px))
    problem = gnome.trail_problem()
    if problem:
        print(problem)


def _state(enabled: bool) -> str:
    return _("on") if enabled else _("off")


def _list() -> None:
    skins = gnome.library_skins(previews=False)
    if not skins:
        print(_("The skin list is empty."))
    current = gnome.current_skin_key()
    for skin, label in zip(skins, gnome.skin_labels(skins)):
        print("*" if skin.key == current else " ", f"{label} ({skin.author})" if skin.author else label)


def _add(paths: list[str], exports: bool) -> None:
    if exports:
        if not gnome.osu_dir().is_dir():
            raise SkinError(_("osu!lazer was not found on this computer."))
        if not gnome.exports_dir().is_dir():
            raise SkinError(_("You haven't exported any skins from osu!lazer yet."))
    if len(paths) == 1 and not exports:
        gnome.add_skin(paths[0])  # says why when it can't be added
        print(_("Skin added to the list"))
        return
    added, skipped = gnome.add_skins(paths)
    if exports:
        added += gnome.add_new_exports(everything=True)
    if skipped:
        print(_("Skins added: {added}, skipped: {skipped}").format(added=added, skipped=skipped))
    elif added:
        print(_("Skins added: {added}").format(added=added))
    else:
        print(_("No new skins to add"))


def _uninstall(keep_data: bool) -> int:
    """Run the uninstall script that install.sh put next to the app."""
    script = gnome.data_dir() / "uninstall.sh"
    if not script.is_file():
        print(_("The uninstall script was not found. Run uninstall.sh from the source folder."), file=sys.stderr)
        return 1
    os.execvp("bash", ["bash", str(script), *(["--keep-data"] if keep_data else [])])


def main() -> int:
    parser = argparse.ArgumentParser(prog="cursor-for-osu")
    parser.add_argument("--version", action="version", version=f"Cursor for osu! {__version__}")
    # effect-off and effect-on are run by the KWin effect, not by people, so they aren't listed.
    commands = parser.add_subparsers(dest="command", metavar="COMMAND")
    commands.add_parser("list", help=_("show the skins in the list"))
    apply_parser = commands.add_parser("apply", help=_("apply a skin"))
    apply_parser.add_argument("skin", help=_("name of a skin in the list, .osk file or skin folder"))
    apply_parser.add_argument(
        "--size",
        type=float,
        help=_("cursor size from 0.1 to 2.0 (default: the last one set, or your osu!lazer setting)"),
    )
    size_parser = commands.add_parser("size", help=_("change the cursor size"))
    size_parser.add_argument("value", type=float, nargs="?", help=_("from 0.1 to 2.0, like in the game"))
    for name, text in (
        ("trail", _("turn the trail on or off")),
        ("system-cursors", _("keep the system's text, resize and similar cursors, or not")),
    ):
        commands.add_parser(name, help=text).add_argument("value", choices=("on", "off"), nargs="?")
    add_parser = commands.add_parser("add", help=_("add skins to the list"))
    add_parser.add_argument("skins", nargs="*", help=_(".osk files or skin folders"))
    add_parser.add_argument(
        "--exports", action="store_true", help=_("add every skin exported from osu!lazer")
    )
    rename_parser = commands.add_parser("rename", help=_("rename a skin in the list"))
    rename_parser.add_argument("skin", help=_("name of a skin in the list"))
    rename_parser.add_argument("name", help=_("the new name"))
    remove_parser = commands.add_parser("remove", help=_("remove a skin from the list"))
    remove_parser.add_argument("skin", help=_("name of a skin in the list"))
    commands.add_parser("reset", help=_("go back to the previous cursor"))
    commands.add_parser("status", help=_("show the applied skin"))
    uninstall_parser = commands.add_parser("uninstall", help=_("remove Cursor for osu! from this computer"))
    uninstall_parser.add_argument(
        "--keep-data", action="store_true", help=_("keep the skin list and settings")
    )
    commands.add_parser("effect-off")
    commands.add_parser("effect-on")
    arguments = parser.parse_args()
    if arguments.command == "add" and not arguments.skins and not arguments.exports:
        add_parser.error(_("Name a skin to add, or use --exports."))

    if arguments.command is None:
        from .gui import run

        return run()
    if arguments.command == "uninstall":
        return _uninstall(arguments.keep_data)
    if arguments.command in ("effect-off", "effect-on"):
        try:
            if arguments.command == "effect-off":
                gnome.plasma_effect_turned_off()
            else:
                gnome.plasma_effect_turned_on()
        except SkinError as error:
            print(error, file=sys.stderr)
            return 1
        return 0

    try:
        if arguments.command == "list":
            _list()
        elif arguments.command == "add":
            _add(arguments.skins, arguments.exports)
        elif arguments.command == "rename":
            gnome.rename_skin(gnome.find_skin(arguments.skin).path, arguments.name)
            print(_("Renamed"))
        elif arguments.command == "remove":
            gnome.remove_skin(gnome.find_skin(arguments.skin).path)
            print(_("Skin removed"))
        elif arguments.command == "trail":
            if arguments.value:
                gnome.set_trail_enabled(arguments.value == "on")
            print(f"{_('Trail')}: {_state(gnome.trail_enabled())}")
        elif arguments.command == "system-cursors":
            if arguments.value:
                gnome.set_keep_system_cursors(arguments.value == "on")
            print(f"{_('Keep system cursors')}: {_state(gnome.keep_system_cursors())}")
        elif arguments.command == "apply":
            _report(gnome.apply_skin(gnome.skin_source(arguments.skin), arguments.size))
        elif arguments.command == "size" and arguments.value is None:
            print(_("Size: {size}").format(size=f"{gnome.cursor_size():.2f}"))
        elif arguments.command == "size":
            result = gnome.set_cursor_size(arguments.value)
            if result:
                _report(result)
            else:
                print(_("Size saved: {size}").format(size=f"{arguments.value:.2f}"))
        elif arguments.command == "reset":
            restored = gnome.reset()
            print(_("Back to: {theme}").format(theme=restored) if restored else _("Nothing to go back to."))
        else:
            print(_("Skin: {name}").format(name=gnome.current_skin() or _("none")))
            print(_("Size: {size}").format(size=f"{gnome.cursor_size():.2f}"))
            print(f"{_('Trail')}: {_state(gnome.trail_enabled())}")
            print(f"{_('Keep system cursors')}: {_state(gnome.keep_system_cursors())}")
            print(_("Trail extension: {state}").format(state=_state(gnome.extension_active())))
            if problem := gnome.trail_problem():
                print(problem)
        if notice := gnome.desktop_notice():
            print(notice)
    except SkinError as error:
        print(error, file=sys.stderr)
        return 1
    except (OSError, subprocess.SubprocessError) as error:
        # Such as gsettings missing or failing. What the command itself said tells the most.
        reason = (getattr(error, "stderr", None) or "").strip() or error
        print(_("Unexpected error: {error}").format(error=reason), file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
