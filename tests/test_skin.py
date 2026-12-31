import io
import json
import struct
import zipfile
from pathlib import Path

import pytest
from PIL import Image

from osu_cursor import gnome, render, system, xcursor
from osu_cursor.skin import SkinError, load_skin, parse_general


def png(width=8, height=8, colour=(255, 0, 0, 255)) -> bytes:
    buffer = io.BytesIO()
    Image.new("RGBA", (width, height), colour).save(buffer, "PNG")
    return buffer.getvalue()


def osk(tmp_path, files: dict[str, bytes], name="skin.osk"):
    path = tmp_path / name
    with zipfile.ZipFile(path, "w") as archive:
        for filename, data in files.items():
            archive.writestr(filename, data)
    return path


def test_prefers_2x_and_ignores_case(tmp_path):
    skin = load_skin(osk(tmp_path, {"Cursor.PNG": png(8), "CURSOR@2x.png": png(16, 16)}))
    assert skin.cursor.scale_adjust == 2
    assert skin.cursor.display_size == (8, 8)


def test_reads_flags_and_name(tmp_path):
    ini = b"\xef\xbb\xbf[General]\r\nName: Cool // note\r\nCursorRotate: 0\r\nCursorCentre:0\r\n"
    skin = load_skin(osk(tmp_path, {"cursor.png": png(), "skin.ini": ini}))
    assert skin.name == "Cool"
    assert not skin.cursor_centre


def test_flags_outside_general_are_ignored():
    assert parse_general(b"[Colours]\nCursorRotate: 0\n") == {}


def test_lines_before_any_header_are_general():
    # A real skin had a stray character in front of its header, osu!lazer still reads it.
    ini = "\ufeff\u00ac[General]\r\nName: #azer8midnight\r\nAuthor: mixed\r\n".encode()
    assert parse_general(ini) == {"name": "#azer8midnight", "author": "mixed"}


def test_disjoint_depends_on_cursormiddle(tmp_path):
    plain = load_skin(osk(tmp_path, {"cursor.png": png(), "cursortrail.png": png()}, "a.osk"))
    full = load_skin(
        osk(tmp_path, {"cursor.png": png(), "cursormiddle.png": png(), "cursortrail.png": png()}, "b.osk")
    )
    assert plain.disjoint_trail
    assert not full.disjoint_trail


def test_transparent_trail_counts_as_no_trail(tmp_path):
    blank = png(1, 1, (0, 0, 0, 0))
    assert load_skin(osk(tmp_path, {"cursor.png": png(), "cursortrail.png": blank})).trail is None


def test_finds_skin_inside_a_parent_folder(tmp_path):
    skin = load_skin(osk(tmp_path, {"My Skin/cursor.png": png()}))
    assert skin.cursor.image.size == (8, 8)


def test_paths_cannot_escape(tmp_path):
    skin = load_skin(osk(tmp_path, {"../../cursor.png": png()}))
    assert skin.cursor is not None
    assert not (tmp_path.parent.parent / "cursor.png").exists()


def test_missing_cursor_is_an_error(tmp_path):
    with pytest.raises(SkinError):
        load_skin(osk(tmp_path, {"skin.ini": b""}))


def test_not_a_zip_is_an_error(tmp_path):
    path = tmp_path / "x.osk"
    path.write_bytes(b"nope")
    with pytest.raises(SkinError):
        load_skin(path)


def write_game_ini(tmp_path, monkeypatch, text):
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path))
    (tmp_path / "osu").mkdir()
    (tmp_path / "osu" / "game.ini").write_text(text)


def test_screen_scaling_shrinks_the_gameplay_area(tmp_path, monkeypatch):
    write_game_ini(
        tmp_path, monkeypatch, "Scaling = Gameplay\nScalingSizeX = 0.67\nScalingSizeY = 0.8\n"
    )
    width, height = gnome.gameplay_area(2560, 1600)
    assert (width, height) == pytest.approx((1715.2, 1280))
    assert render.gameplay_scale(width, height, 1) == pytest.approx(1280 / 768)


def test_screen_scaling_off_uses_the_whole_screen(tmp_path, monkeypatch):
    write_game_ini(tmp_path, monkeypatch, "Scaling = Off\nScalingSizeX = 0.5\nScalingSizeY = 0.5\n")
    assert gnome.gameplay_area(2560, 1600) == (2560, 1600)


def test_gameplay_scale_matches_stable_ratio():
    assert render.gameplay_scale(1024, 768, 1) == 1
    assert render.gameplay_scale(2560, 1600, 1) == pytest.approx(1600 / 768)
    # Narrower than 4:3 is limited by width.
    assert render.gameplay_scale(768, 1024, 1) == pytest.approx(576 / 768)


def test_xcursor_layout():
    image = Image.new("RGBa", (2, 1), (10, 20, 30, 255))
    data = xcursor.encode([xcursor.Frame(image, 1, 0, 50)], 24)

    assert data[:4] == b"Xcur"
    header_size, version, count = struct.unpack("<III", data[4:16])
    assert (header_size, version, count) == (16, 0x10000, 1)

    kind, nominal, position = struct.unpack("<III", data[16:28])
    assert (kind, nominal) == (0xFFFD0002, 24)
    fields = struct.unpack("<9I", data[position : position + 36])
    assert fields == (36, 0xFFFD0002, 24, 1, 2, 1, 1, 0, 50)
    assert data[position + 36 : position + 40] == bytes([30, 20, 10, 255])
    assert len(data) == position + 36 + 8


@pytest.fixture
def desktop(tmp_path, monkeypatch):
    settings = {"cursor-theme": "'Adwaita'", "cursor-size": "24"}
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path / "data"))
    monkeypatch.setattr(gnome, "screen_size", lambda: (1024, 768))
    monkeypatch.setattr(gnome, "enable_extension", lambda: None)
    monkeypatch.setattr(gnome, "extension_active", lambda: True)
    monkeypatch.setattr(gnome, "_interface_get", settings.__getitem__)
    monkeypatch.setattr(gnome, "_interface_set", settings.__setitem__)
    (tmp_path / "data" / "icons").mkdir(parents=True)
    return settings


def test_size_change_redraws_the_applied_skin(tmp_path, desktop):
    ini = b"[General]\nCursorRotate: 0\n"
    gnome.apply_skin(osk(tmp_path, {"cursor.png": png(40, 40), "skin.ini": ini}), 1.0)
    first_theme = desktop["cursor-theme"]

    result = gnome.set_cursor_size(0.5)

    assert result.size_px == 20
    assert result.skin_name == "skin"
    assert desktop["cursor-theme"] != first_theme
    assert gnome.cursor_size() == 0.5
    assert not (gnome.icons_dir() / first_theme).exists()


def test_new_skin_keeps_the_chosen_size(tmp_path, desktop):
    gnome.apply_skin(osk(tmp_path, {"cursor.png": png(40, 40)}, "a.osk"), 1.5)
    assert gnome.apply_skin(osk(tmp_path, {"cursor.png": png(40, 40)}, "b.osk")).size_px == 60


def test_size_outside_the_game_range_is_refused(desktop):
    with pytest.raises(SkinError):
        gnome.set_cursor_size(2.5)


def test_a_skin_without_a_trail_is_not_reported_as_a_problem(tmp_path, desktop):
    blank = png(1, 1, (0, 0, 0, 0))
    gnome.apply_skin(osk(tmp_path, {"cursor.png": png(), "cursortrail.png": blank}), 1.0)
    assert gnome.trail_problem() is None


def library(tmp_path, monkeypatch):
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path / "data"))
    source = tmp_path / "downloads"
    source.mkdir()
    return source


def test_library_lists_added_skins_by_name(tmp_path, monkeypatch):
    source = library(tmp_path, monkeypatch)
    trail = {"cursor.png": png(), "cursortrail.png": png(),
             "skin.ini": b"[General]\nName: B   skin\nAuthor:  some   one // a comment\n"}
    gnome.add_skin(osk(source, trail, "b.osk"))
    gnome.add_skin(osk(source, {"cursor.png": png(colour=(0, 255, 0, 255))}, "a.osk"))
    (gnome.skins_dir() / "broken.osk").write_bytes(b"not a zip")

    skins = gnome.library_skins()

    assert [skin.name for skin in skins] == ["a", "B skin"]
    assert [skin.has_trail for skin in skins] == [False, True]
    assert [skin.author for skin in skins] == ["", "some one"]
    # Without a trail the picture is square, so the cursor sits in the middle of the card.
    assert Image.open(io.BytesIO(skins[0].preview_png)).size == (112, 112)
    assert Image.open(io.BytesIO(skins[1].preview_png)).size == (420, 112)


def test_an_oversized_cursor_says_so(tmp_path):
    with pytest.raises(SkinError, match="too large .4097×1"):
        load_skin(osk(tmp_path, {"cursor.png": png(4097, 1)}))


def test_a_missing_cursor_still_says_it_is_missing(tmp_path):
    with pytest.raises(SkinError, match="has no cursor.png"):
        load_skin(osk(tmp_path, {"hitcircle.png": png()}))


def test_an_oversized_2x_falls_back_to_the_normal_cursor(tmp_path):
    skin = load_skin(osk(tmp_path, {"cursor@2x.png": png(4097, 1), "cursor.png": png(8, 8)}))
    assert skin.cursor.scale_adjust == 1


def spinning(tmp_path, side):
    return load_skin(osk(tmp_path, {"cursor.png": png(side, side)}))


def visible_area(image):
    return sum(1 for value in image.convert("RGBA").getchannel("A").tobytes() if value)


def canvas_for(tmp_path, image, ini=b"[General]\nCursorRotate: 0\nCursorCentre: 1\n", scale=1.0):
    buffer = io.BytesIO()
    image.save(buffer, "PNG")
    return render.build_frames(load_skin(osk(tmp_path, {"cursor.png": buffer.getvalue(), "skin.ini": ini})), scale)[0]


def test_the_canvas_stops_at_the_visible_part(tmp_path):
    image = Image.new("RGBA", (100, 100))
    image.paste((255, 0, 0, 255), (45, 45, 55, 55))
    frame = canvas_for(tmp_path, image)
    assert frame.image.width < 40
    assert (frame.hot_x, frame.hot_y) == (frame.image.width // 2, frame.image.height // 2)
    assert visible_area(frame.image) == 100


@pytest.mark.parametrize("centre", [b"1", b"0"])
def test_nothing_visible_is_cut_off_at_the_corners(tmp_path, centre):
    image = Image.new("RGBA", (64, 64))
    for corner in ((0, 0), (63, 0), (0, 63), (63, 63)):
        image.putpixel(corner, (255, 0, 0, 255))
    frame = canvas_for(tmp_path, image, b"[General]\nCursorRotate: 0\nCursorCentre: " + centre + b"\n")
    assert visible_area(frame.image) == 4


def test_a_fully_transparent_cursor_still_gets_a_canvas(tmp_path):
    frame = canvas_for(tmp_path, Image.new("RGBA", (16, 16)))
    assert frame.image.size == (1, 1)


def test_every_skin_is_still_even_when_it_asks_to_spin(tmp_path):
    ini = b"[General]\nCursorRotate: 1\nCursorTrailRotate: 1\n"
    frames = render.build_frames(load_skin(osk(tmp_path, {"cursor.png": png(16, 16), "skin.ini": ini})), 1.0)
    assert [frame.delay_ms for frame in frames] == [0]


def test_a_skin_that_does_not_say_stays_still_too(tmp_path):
    assert len(render.build_frames(spinning(tmp_path, 16), 1.0)) == 1


def test_a_top_left_cursor_keeps_its_hotspot(tmp_path):
    image = Image.new("RGBA", (40, 40))
    image.paste((255, 0, 0, 255), (10, 10, 20, 20))
    frame = canvas_for(tmp_path, image, b"[General]\nCursorCentre: 0\n")
    assert (frame.hot_x, frame.hot_y) == (0, 0)
    assert frame.image.size == (20, 20)


def test_the_hotspot_stays_inside_a_ring_shaped_corner_cursor(tmp_path):
    image = Image.new("RGBA", (100, 100))
    image.paste((255, 0, 0, 255), (70, 70, 80, 80))
    frame = canvas_for(tmp_path, image)
    assert 0 <= frame.hot_x < frame.image.width and 0 <= frame.hot_y < frame.image.height
    assert (frame.hot_x, frame.hot_y) == (0, 0)
    assert frame.image.size == (30, 30)


def test_a_larger_cursormiddle_is_not_cut_off(tmp_path):
    cursor = png(8, 8)
    middle = png(32, 32, (0, 255, 0, 255))
    skin = load_skin(osk(tmp_path, {"cursor.png": cursor, "cursormiddle.png": middle}))
    frame = render.build_frames(skin, 1.0)[0]
    assert frame.image.size == (32, 32)
    assert (frame.hot_x, frame.hot_y) == (16, 16)


def test_the_trail_state_says_nothing_about_spinning(tmp_path, desktop):
    ini = b"[General]\nCursorRotate: 1\nCursorTrailRotate: 1\n"
    gnome.apply_skin(osk(tmp_path, {"cursor.png": png(), "cursortrail.png": png(), "skin.ini": ini}), 1.0)
    state = json.loads((gnome.data_dir() / "state.json").read_text())
    assert "rotate" not in state["trail"]


def test_a_huge_cursor_is_refused_before_it_is_resized(tmp_path, monkeypatch):
    skin = spinning(tmp_path, 16)
    monkeypatch.setattr(render, "MAX_CURSOR_BYTES", 16)
    monkeypatch.setattr(render, "_scaled", lambda *_args: pytest.fail("resized anyway"))
    with pytest.raises(SkinError, match="too large"):
        render.build_frames(skin, 1.0)


def test_a_refused_cursor_leaves_the_applied_skin_alone(tmp_path, desktop, monkeypatch):
    gnome.apply_skin(osk(tmp_path, {"cursor.png": png(16, 16)}, "a.osk"), 1.0)
    theme = desktop["cursor-theme"]
    monkeypatch.setattr(render, "MAX_CURSOR_BYTES", 16)

    with pytest.raises(SkinError, match="too large"):
        gnome.apply_skin(osk(tmp_path, {"cursor.png": png(32, 32)}, "b.osk"), 1.0)

    assert desktop["cursor-theme"] == theme
    assert gnome.current_skin() == "a"
    assert [entry.name for entry in gnome.icons_dir().iterdir()] == [theme]


def test_library_is_empty_before_anything_is_added(tmp_path, monkeypatch):
    library(tmp_path, monkeypatch)
    assert gnome.library_skins() == []


def test_add_keeps_only_cursor_files_and_leaves_the_original(tmp_path, monkeypatch):
    source = library(tmp_path, monkeypatch)
    original = osk(
        source,
        {"cursor.png": png(), "cursortrail-0.png": png(), "hitcircle.png": png(), "skin.ini": b""},
        "a.osk",
    )
    before = original.read_bytes()

    gnome.add_skin(original)

    assert original.read_bytes() == before
    assert sorted(file.name for file in (gnome.skins_dir() / "a").iterdir()) == ["cursor.png", "skin.ini"]


def test_add_refuses_the_same_skin_twice(tmp_path, monkeypatch):
    source = library(tmp_path, monkeypatch)
    files = {"cursor.png": png()}
    gnome.add_skin(osk(source, files, "a.osk"))
    with pytest.raises(SkinError, match="already in the list"):
        gnome.add_skin(osk(source, files, "b.osk"))


def test_add_refuses_a_skin_with_no_cursor(tmp_path, monkeypatch):
    source = library(tmp_path, monkeypatch)
    with pytest.raises(SkinError):
        gnome.add_skin(osk(source, {"hitcircle.png": png()}, "a.osk"))
    assert gnome.library_skins() == []


def test_different_skins_with_one_file_name_are_both_kept(tmp_path, monkeypatch):
    source = library(tmp_path, monkeypatch)
    gnome.add_skin(osk(source, {"cursor.png": png()}, "a.osk"))
    gnome.add_skin(osk(source, {"cursor.png": png(colour=(0, 255, 0, 255))}, "a.osk"))
    assert sorted(path.name for path in gnome.skins_dir().iterdir()) == ["a", "a (2)"]


def test_remove_deletes_only_the_library_copy(tmp_path, monkeypatch):
    source = library(tmp_path, monkeypatch)
    original = osk(source, {"cursor.png": png()}, "a.osk")
    gnome.add_skin(original)

    gnome.remove_skin(gnome.library_skins()[0].path)

    assert gnome.library_skins() == []
    assert original.exists()


def test_remove_refuses_files_outside_the_library(tmp_path, monkeypatch):
    source = library(tmp_path, monkeypatch)
    original = osk(source, {"cursor.png": png()}, "a.osk")
    with pytest.raises(SkinError):
        gnome.remove_skin(original)
    assert original.exists()


def test_exports_are_added_once_as_cursor_files_only(tmp_path, monkeypatch):
    library(tmp_path, monkeypatch)
    exports = gnome.exports_dir()
    exports.mkdir(parents=True)
    original = osk(exports, {"cursor.png": png(), "hitcircle.png": png()}, "a.osk")
    osk(exports, {"cursor.png": png()}, "a (1).osk")
    osk(exports, {"cursor.png": png(colour=(0, 255, 0, 255))}, "b.OSK")
    osk(exports, {"hitcircle.png": png()}, "no-cursor.osk")
    (exports / "broken.osk").write_bytes(b"not a zip")
    (exports / "notes.txt").write_text("skip me")
    before = original.read_bytes()

    assert gnome.add_new_exports() == 2
    assert gnome.add_new_exports() == 0

    assert sorted(path.name for path in gnome.skins_dir().iterdir()) == ["a", "b"]
    assert original.read_bytes() == before
    assert [file.name for file in (gnome.skins_dir() / "a").iterdir()] == ["cursor.png"]


def test_a_look_with_nothing_new_doesnt_read_the_library(tmp_path, monkeypatch):
    library(tmp_path, monkeypatch)
    exports = gnome.exports_dir()
    exports.mkdir(parents=True)
    osk(exports, {"cursor.png": png()}, "a.osk")
    assert gnome.add_new_exports() == 1

    reads = []
    stored = gnome._stored_skins
    monkeypatch.setattr(gnome, "_stored_skins", lambda: reads.append(1) or stored())
    assert gnome.add_new_exports() == 0
    assert reads == []  # every export was seen before

    osk(exports, {"cursor.png": png(colour=(0, 255, 0, 255))}, "b.osk")
    osk(exports, {"cursor.png": png()}, "a (1).osk")  # the same cursor as a
    assert gnome.add_new_exports() == 1
    assert reads == [1]  # read once for both new exports


def test_add_exports_without_an_exports_folder(tmp_path, monkeypatch):
    library(tmp_path, monkeypatch)
    assert gnome.add_new_exports() == 0


def test_a_removed_export_does_not_come_back(tmp_path, monkeypatch):
    library(tmp_path, monkeypatch)
    exports = gnome.exports_dir()
    exports.mkdir(parents=True)
    osk(exports, {"cursor.png": png()}, "a.osk")
    assert gnome.add_new_exports() == 1

    gnome.remove_skin(gnome.skins_dir() / "a")
    assert gnome.add_new_exports() == 0
    assert not any(gnome.skins_dir().iterdir())

    # Adding all of them brings it back.
    assert gnome.add_new_exports(everything=True) == 1
    assert gnome.add_new_exports(everything=True) == 0
    gnome.remove_skin(gnome.skins_dir() / "a")

    # Exporting it again makes a new file, which counts as a new export.
    osk(exports, {"cursor.png": png()}, "a (1).osk")
    assert gnome.add_new_exports() == 1


def test_an_unfinished_export_is_tried_again(tmp_path, monkeypatch):
    library(tmp_path, monkeypatch)
    exports = gnome.exports_dir()
    exports.mkdir(parents=True)
    (exports / "a.osk").write_bytes(b"still being written")
    assert gnome.add_new_exports() == 0

    osk(exports, {"cursor.png": png()}, "a.osk")
    assert gnome.add_new_exports() == 1


def test_deleted_exports_are_forgotten(tmp_path, monkeypatch):
    library(tmp_path, monkeypatch)
    exports = gnome.exports_dir()
    exports.mkdir(parents=True)
    osk(exports, {"cursor.png": png()}, "a.osk").unlink()
    osk(exports, {"cursor.png": png()}, "b.osk")
    gnome.add_new_exports()
    (exports / "b.osk").unlink()
    gnome.add_new_exports()
    assert gnome._settings()["seen_exports"] == []


def test_rename_changes_the_listed_name_only(tmp_path, monkeypatch):
    source = library(tmp_path, monkeypatch)
    files = {"cursor.png": png(), "skin.ini": b"[General]\nName: Old\n"}
    original = osk(source, files, "a.osk")
    gnome.add_skin(original)
    before = gnome.library_skins()[0]

    gnome.rename_skin(before.path, "  Yeni   isim ")

    after = gnome.library_skins()[0]
    assert (after.name, after.path, after.key) == ("Yeni isim", before.path, before.key)
    with zipfile.ZipFile(original) as untouched:
        assert gnome.NAME_ENTRY not in untouched.namelist()
    with pytest.raises(SkinError, match="already in the list"):
        gnome.add_skin(original)


def test_rename_refuses_empty_names_and_outside_files(tmp_path, monkeypatch):
    source = library(tmp_path, monkeypatch)
    original = osk(source, {"cursor.png": png()}, "a.osk")
    gnome.add_skin(original)
    with pytest.raises(SkinError, match="empty"):
        gnome.rename_skin(gnome.library_skins()[0].path, "   ")
    with pytest.raises(SkinError):
        gnome.rename_skin(original, "x")


def test_a_name_inside_a_downloaded_skin_is_not_used(tmp_path, monkeypatch):
    source = library(tmp_path, monkeypatch)
    gnome.add_skin(osk(source, {"cursor.png": png(), gnome.NAME_ENTRY: b"sneaky"}, "a.osk"))
    assert gnome.library_skins()[0].name == "a"


def test_renaming_the_applied_skin_updates_it_and_survives_a_size_change(tmp_path, desktop):
    source = tmp_path / "downloads"
    source.mkdir()
    gnome.add_skin(osk(source, {"cursor.png": png(40, 40)}, "a.osk"))
    skin = gnome.library_skins()[0]
    gnome.apply_skin(skin.path, 1.0)

    gnome.rename_skin(skin.path, "Yeni")
    assert gnome.current_skin() == "Yeni"
    assert gnome.current_skin_key() == skin.key

    gnome.set_cursor_size(1.5)
    assert gnome.current_skin() == "Yeni"

    gnome.apply_skin(gnome.library_skins()[0].path, 1.0)
    assert gnome.current_skin() == "Yeni"


def skin_folder(parent, name, files):
    folder = parent / name
    folder.mkdir()
    for filename, data in files.items():
        (folder / filename).write_bytes(data)
    return folder


def test_a_folder_can_be_added_and_keeps_the_dots_in_its_name(tmp_path, monkeypatch):
    source = library(tmp_path, monkeypatch)
    folder = skin_folder(
        source, "Skin v1.2", {"Cursor.PNG": png(), "hitcircle.png": png(), gnome.NAME_ENTRY: b"sneaky"}
    )

    gnome.add_skin(folder)

    skin = gnome.library_skins()[0]
    assert (skin.name, skin.path.name) == ("Skin v1.2", "Skin v1.2")
    assert [file.name for file in skin.path.iterdir()] == ["cursor.png"]
    assert sorted(file.name for file in folder.iterdir()) == sorted(
        ["Cursor.PNG", "hitcircle.png", gnome.NAME_ENTRY]
    )


def test_a_folder_and_an_osk_of_one_skin_count_as_the_same(tmp_path, monkeypatch):
    source = library(tmp_path, monkeypatch)
    files = {"cursor.png": png()}
    gnome.add_skin(skin_folder(source, "folder", files))
    with pytest.raises(SkinError, match="already in the list"):
        gnome.add_skin(osk(source, files, "a.osk"))


def test_a_folder_without_a_cursor_is_refused(tmp_path, monkeypatch):
    source = library(tmp_path, monkeypatch)
    with pytest.raises(SkinError):
        gnome.add_skin(skin_folder(source, "empty", {"hitcircle.png": png()}))
    assert gnome.library_skins() == []


def test_old_archives_become_folders_and_keep_their_names(tmp_path, monkeypatch):
    library(tmp_path, monkeypatch)
    gnome.skins_dir().mkdir(parents=True)
    osk(gnome.skins_dir(), {"cursor.png": png(), gnome.NAME_ENTRY: "Özel".encode()}, "a.osk")
    (gnome.skins_dir() / "broken.osk").write_bytes(b"not a zip")

    skins = gnome.library_skins()

    assert [(skin.name, skin.path.name) for skin in skins] == [("Özel", "a")]
    assert skins[0].path.is_dir()
    assert not (gnome.skins_dir() / "a.osk").exists()
    assert (gnome.skins_dir() / "broken.osk").exists()


def test_remove_deletes_the_whole_folder(tmp_path, monkeypatch):
    source = library(tmp_path, monkeypatch)
    gnome.add_skin(osk(source, {"cursor.png": png()}, "a.osk"))
    folder = gnome.library_skins()[0].path
    gnome.rename_skin(folder, "Yeni")

    gnome.remove_skin(folder)

    assert not folder.exists()
    assert list(gnome.skins_dir().iterdir()) == []


def test_add_skins_goes_on_after_a_bad_one(tmp_path, monkeypatch):
    source = library(tmp_path, monkeypatch)
    first = osk(source, {"cursor.png": png()}, "a.osk")
    second = osk(source, {"cursor.png": png(colour=(0, 255, 0, 255))}, "b.osk")
    broken = source / "broken.osk"
    broken.write_bytes(b"not a zip")

    assert gnome.add_skins([str(first), str(broken), str(first), str(second)]) == (2, 2)
    assert sorted(skin.name for skin in gnome.library_skins()) == ["a", "b"]


def damaged_osk(folder, name, damage):
    """A skin whose archive opens fine but whose cursor.png can't be read."""
    path = osk(folder, {"cursor.png": png()}, name)
    data = bytearray(path.read_bytes())
    central = data.rindex(b"PK\x01\x02")
    if damage == "encrypted":
        data[6] = data[central + 8] = 1
    elif damage == "unknown compression":
        data[8] = data[central + 10] = 99
    elif damage == "broken compression":
        data[8] = data[central + 10] = zipfile.ZIP_DEFLATED
        data[40:50] = b"\xff" * 10
    else:
        data[60] ^= 0xFF  # the checksum no longer matches
    path.write_bytes(data)
    return path


DAMAGES = ["encrypted", "unknown compression", "broken compression", "bad checksum"]


@pytest.mark.parametrize("damage", DAMAGES)
def test_an_unreadable_archive_is_refused_with_a_message(tmp_path, damage):
    with pytest.raises(SkinError, match="skin.osk is not a valid .osk file"):
        load_skin(damaged_osk(tmp_path, "skin.osk", damage))


@pytest.mark.parametrize("damage", DAMAGES)
def test_an_unreadable_skin_does_not_stop_the_others(tmp_path, monkeypatch, damage):
    library(tmp_path, monkeypatch)
    exports = gnome.exports_dir()
    exports.mkdir(parents=True)
    broken = damaged_osk(exports, "a.osk", damage)
    good = osk(exports, {"cursor.png": png()}, "good.osk")

    assert gnome.add_skins([str(broken), str(good)]) == (1, 1)
    gnome.remove_skin(gnome.library_skins()[0].path)
    assert gnome.add_new_exports() == 1

    # Damaged contents may be a file still being written, those are looked at again.
    osk(exports, {"cursor.png": png(colour=(0, 255, 0, 255))}, "a.osk")
    assert gnome.add_new_exports() == (1 if damage in DAMAGES[2:] else 0)


def test_a_folder_that_vanishes_during_a_read_is_skipped(tmp_path, monkeypatch):
    source = library(tmp_path, monkeypatch)
    gnome.add_skin(osk(source, {"cursor.png": png()}, "a.osk"))
    gnome.add_skin(osk(source, {"cursor.png": png(colour=(0, 255, 0, 255))}, "b.osk"))
    real = gnome.read_cursor_files

    def flaky(path):
        if Path(path).name == "a":
            raise FileNotFoundError(path)
        return real(path)

    monkeypatch.setattr(gnome, "read_cursor_files", flaky)
    assert [skin.name for skin in gnome.library_skins()] == ["b"]


def test_removing_the_skin_in_use_goes_back_to_the_previous_cursor(tmp_path, desktop):
    source = tmp_path / "downloads"
    source.mkdir()
    gnome.add_skin(osk(source, {"cursor.png": png(16, 16)}, "a.osk"))
    skin = gnome.library_skins()[0]
    gnome.apply_skin(skin.path, 1.0)

    gnome.remove_skin(skin.path)

    assert desktop["cursor-theme"] == "Adwaita"
    assert gnome.current_skin() is None
    assert gnome.library_skins() == []


def test_removing_another_skin_keeps_the_cursor_in_use(tmp_path, desktop):
    source = tmp_path / "downloads"
    source.mkdir()
    gnome.add_skin(osk(source, {"cursor.png": png(16, 16)}, "a.osk"))
    gnome.add_skin(osk(source, {"cursor.png": png(16, 16, (0, 255, 0, 255))}, "b.osk"))
    used, other = gnome.library_skins()
    gnome.apply_skin(used.path, 1.0)
    theme = desktop["cursor-theme"]

    gnome.remove_skin(other.path)

    assert desktop["cursor-theme"] == theme
    assert gnome.current_skin() == "a"


def test_current_skin_key_matches_the_library_skin(tmp_path, monkeypatch):
    source = library(tmp_path, monkeypatch)
    files = {"cursor.png": png()}
    gnome.add_skin(osk(source, files, "a.osk"))
    gnome._keep_source(files, "kept")
    assert gnome.current_skin_key() == gnome.library_skins()[0].key


def test_game_cursor_size_is_kept_in_range(tmp_path, monkeypatch):
    write_game_ini(tmp_path, monkeypatch, "GameplayCursorSize = 9\n")
    assert gnome.has_game_cursor_size()
    assert gnome.game_cursor_size() == gnome.MAX_CURSOR_SIZE


def test_settings_keep_each_other(tmp_path, monkeypatch):
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path))
    gnome._save_cursor_size(1.5)
    gnome.set_trail_enabled(False)
    gnome._save_cursor_size(0.5)
    assert gnome.cursor_size() == 0.5
    assert not gnome.trail_enabled()


def test_turning_the_trail_off_updates_the_running_state(tmp_path, monkeypatch):
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path))
    state = gnome.data_dir() / "state.json"
    state.parent.mkdir(parents=True)
    state.write_text('{"skin": "s", "trail": {"file": "x"}}')
    gnome.set_trail_enabled(False)
    assert json.loads(state.read_text()) == {
        "skin": "s", "trail": {"file": "x"}, "trail_enabled": False,
    }


@pytest.mark.parametrize(
    ("info", "expected"),
    [
        ({"state": 1.0}, None),
        ({"state": 4.0}, "doesn't support"),
        ({"state": 3.0, "error": "boom"}, "boom"),
        ({"state": 2.0}, "Extensions app"),
        ({}, "Log out"),
    ],
)
def test_trail_problem_names_the_extension_state(tmp_path, monkeypatch, info, expected):
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path))
    state = gnome.data_dir() / "state.json"
    state.parent.mkdir(parents=True)
    state.write_text('{"skin": "s", "trail": {"file": "x"}}')
    monkeypatch.setattr(gnome, "_extension_info", lambda: info)
    problem = gnome.trail_problem()
    assert problem is None if expected is None else expected in problem


def test_no_warning_when_the_trail_is_turned_off(tmp_path, monkeypatch):
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path))
    state = gnome.data_dir() / "state.json"
    state.parent.mkdir(parents=True)
    state.write_text('{"skin": "s", "trail": null}')
    gnome.set_trail_enabled(False)
    assert gnome.trail_problem() is None


def alpha_at(image, x):
    return image.getpixel((x, image.height // 2))[3]


def preview_of(tmp_path, files):
    return render.preview(load_skin(osk(tmp_path, files)), 192, 96)


def test_preview_shows_a_stamped_trail_fading_behind_the_cursor(tmp_path):
    image = preview_of(tmp_path, {"cursor.png": png(), "cursortrail.png": png(2, 2)})
    assert alpha_at(image, 144) == 255
    assert 0 < alpha_at(image, 40) < alpha_at(image, 90) < 255


def test_preview_builds_up_a_continuous_trail(tmp_path):
    colour = (40, 40, 40, 100)
    files = {
        "cursor.png": png(colour=(0, 0, 0, 0)),
        "cursormiddle.png": png(2, 2),
        "cursortrail.png": png(colour=colour),
    }
    image = preview_of(tmp_path, files)
    # The parts sit 38 pixels apart and are 96 wide, so only x=100 is covered by two.
    assert alpha_at(image, 100) == pytest.approx(alpha_at(image, 120) + alpha_at(image, 40), abs=2)
    assert alpha_at(image, 120) > alpha_at(image, 40) > 0


def test_preview_without_a_trail_leaves_the_left_side_empty(tmp_path):
    image = preview_of(tmp_path, {"cursor.png": png()})
    assert alpha_at(image, 144) == 255
    assert alpha_at(image, 40) == 0


def test_preview_keeps_a_top_left_cursor_on_the_canvas(tmp_path):
    ini = b"[General]\nCursorCentre: 0\n"
    image = preview_of(tmp_path, {"cursor.png": png(), "skin.ini": ini})
    assert alpha_at(image, 144) == 255


def test_watching_exports_is_on_until_turned_off(tmp_path, monkeypatch):
    library(tmp_path, monkeypatch)
    assert gnome.watch_exports_enabled()
    gnome.set_watch_exports_enabled(False)
    assert not gnome.watch_exports_enabled()
    gnome.set_watch_exports_enabled(True)
    assert gnome.watch_exports_enabled()


def test_xcursor_reads_back_what_it_writes():
    small = xcursor.Frame(Image.new("RGBa", (2, 1), (10, 20, 30, 255)), 1, 0, 50)
    large = xcursor.Frame(Image.new("RGBa", (4, 4), (0, 0, 0, 128)), 3, 3, 0)
    images = xcursor.decode(xcursor.encode_sized([(24, small), (48, large)]))
    assert [(size, frame.image.size, frame.hot_x, frame.delay_ms) for size, frame in images] == [
        (24, (2, 1), 1, 50),
        (48, (4, 4), 3, 0),
    ]
    assert images[0][1].image.tobytes() == small.image.tobytes()


@pytest.mark.parametrize("data", [b"", b"nope", xcursor.encode([xcursor.Frame(Image.new("RGBa", (8, 8)), 0, 0)], 24)[:-10]])
def test_xcursor_refuses_broken_files(data):
    with pytest.raises(ValueError):
        xcursor.decode(data)


def test_skin_colour_finds_the_main_colour_and_greys():
    red_ring = Image.new("RGBA", (16, 16), (255, 255, 255, 255))
    red_ring.paste((220, 30, 30, 255), (0, 0, 16, 6))
    hue, saturation = system.skin_colour(red_ring)
    assert hue < 0.05 or hue > 0.95
    assert saturation > 0.5
    assert system.skin_colour(Image.new("RGBA", (8, 8), (200, 200, 200, 255))) == (0.0, 0.0)
    assert system.skin_colour(Image.new("RGBA", (8, 8))) == (0.0, 0.0)


def test_tint_keeps_dark_and_light_parts_apart():
    image = Image.new("RGBA", (2, 1))
    image.putpixel((0, 0), (0, 0, 0, 255))
    image.putpixel((1, 0), (255, 255, 255, 255))
    tinted = system.tint(image.convert("RGBa"), 0.6, 0.9).convert("RGBA")
    dark, light = tinted.getpixel((0, 0)), tinted.getpixel((1, 0))
    assert dark[2] > dark[0] and light[2] > light[0]  # both blue
    assert sum(light[:3]) - sum(dark[:3]) > 400
    assert dark[3] == light[3] == 255


def cursor_theme(root: Path, name: str, shapes: dict[str, str], inherits: str = ""):
    """A cursor theme with plain files for the shapes, and symlinks for name -> target entries."""
    cursors = root / name / "cursors"
    cursors.mkdir(parents=True)
    (root / name / "index.theme").write_text(f"[Icon Theme]\nName={name}\nInherits={inherits}\n")
    frame = xcursor.Frame(Image.new("RGBa", (4, 4), (0, 0, 0, 255)), 1, 1)
    for shape, target in shapes.items():
        if target:
            (cursors / shape).symlink_to(target)
        else:
            (cursors / shape).write_bytes(xcursor.encode_sized([(24, frame), (48, frame)]))


@pytest.fixture
def themes(tmp_path, desktop, monkeypatch):
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    monkeypatch.setenv("XDG_DATA_DIRS", str(tmp_path / "system"))
    icons = tmp_path / "data" / "icons"
    cursor_theme(icons, "Base", {"default": "", "move": "default", "ew-resize": ""})
    cursor_theme(icons, "Mine", {"text": "", "xterm": "text"}, inherits="Base")
    desktop["cursor-theme"] = "'Mine'"
    return desktop


def test_system_cursors_come_from_the_previous_theme(tmp_path, themes):
    skin = osk(tmp_path, {"cursor.png": png(40, 40, (30, 60, 220, 255))})
    gnome.apply_skin(skin, 1.0)
    cursors = gnome.icons_dir() / themes["cursor-theme"] / "cursors"
    assert (cursors / "text").resolve() == cursors / "left_ptr"

    gnome.set_keep_system_cursors(True)
    cursors = gnome.icons_dir() / themes["cursor-theme"] / "cursors"
    assert not (cursors / "text").is_symlink()
    assert (cursors / "xterm").resolve() == cursors / "text"
    assert not (cursors / "ew-resize").is_symlink()  # inherited from Base
    assert (cursors / "move").resolve() == cursors / "left_ptr"  # Base draws it as its arrow
    assert (cursors / "pointer").resolve() == cursors / "left_ptr"
    images = xcursor.decode((cursors / "text").read_bytes())
    assert [size for size, _frame in images] == [24, 48]
    red, _green, blue, _alpha = images[0][1].image.convert("RGBA").getpixel((0, 0))
    assert blue > red  # coloured like the blue skin

    # The extension draws no trail behind the kept shapes, it knows the skin cursor by these.
    own = xcursor.decode((cursors / "left_ptr").read_bytes())[0][1]
    state = json.loads((gnome.data_dir() / "state.json").read_text())
    assert state["skin_cursor"] == {
        "width": own.image.width,
        "height": own.image.height,
        "hot_x": own.hot_x,
        "hot_y": own.hot_y,
    }

    gnome.set_keep_system_cursors(False)
    cursors = gnome.icons_dir() / themes["cursor-theme"] / "cursors"
    assert (cursors / "text").resolve() == cursors / "left_ptr"
    assert json.loads((gnome.data_dir() / "state.json").read_text())["skin_cursor"] is None


def test_system_cursors_setting_without_a_skin_only_saves(themes):
    assert not gnome.keep_system_cursors()
    assert gnome.set_keep_system_cursors(True) is None
    assert gnome.keep_system_cursors()


def test_osu_folder_follows_storage_ini_and_flatpak(tmp_path, monkeypatch):
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path / "data"))
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    default = tmp_path / "data" / "osu"
    assert gnome.osu_dir() == default

    flatpak = tmp_path / "home" / ".var/app/sh.ppy.osu/data/osu"
    flatpak.mkdir(parents=True)
    assert gnome.osu_dir() == flatpak  # only the Flatpak build is installed

    default.mkdir(parents=True)
    assert gnome.osu_dir() == default

    moved = tmp_path / "games" / "osu data"
    (default / "storage.ini").write_text(f"FullPath = {moved}\n")
    assert gnome.osu_dir() == default  # the folder it names doesn't exist
    moved.mkdir(parents=True)
    assert gnome.osu_dir() == moved
    assert gnome.exports_dir() == moved / "exports"
    (moved / "game.ini").write_text("GameplayCursorSize = 0.7\n")
    assert gnome.game_cursor_size() == 0.7


def test_settings_survive_writes_from_several_threads(tmp_path, monkeypatch):
    import threading

    library(tmp_path, monkeypatch)
    threads = [
        threading.Thread(target=gnome._save_setting, args=(f"key{number}", number))
        for number in range(20)
    ]
    for thread in threads:
        thread.start()
    for thread in threads:
        thread.join()
    assert gnome._settings() == {f"key{number}": number for number in range(20)}
    assert not list(gnome.data_dir().glob(".*.tmp"))


def test_enabling_the_extension_replaces_its_old_name(monkeypatch):
    settings = {"enabled-extensions": f"['other@example.com', '{gnome.OLD_EXTENSION_UUIDS[0]}']"}

    def fake(*args):
        if args[0] == "get":
            return settings[args[2]]
        settings[args[2]] = args[3]
        return ""

    monkeypatch.setattr(gnome, "_gsettings", fake)
    gnome.enable_extension()
    assert settings["enabled-extensions"] == f"['other@example.com', '{gnome.EXTENSION_UUID}']"
    gnome.enable_extension()  # already right, left alone
    assert settings["enabled-extensions"] == f"['other@example.com', '{gnome.EXTENSION_UUID}']"


def test_the_desktop_entry_icon_is_in_the_project():
    root = Path(__file__).resolve().parent.parent
    entry = (root / "data" / "cursor-for-osu.desktop").read_text()
    icon = next(line.split("=", 1)[1] for line in entry.splitlines() if line.startswith("Icon="))
    icons = root / "data" / "icons" / "hicolor"
    assert (icons / "scalable" / "apps" / f"{icon}.svg").is_file()
    assert (icons / "symbolic" / "apps" / f"{icon}-symbolic.svg").is_file()
    from osu_cursor.gui import APP_ID

    assert icon == APP_ID  # the window looks its icon up by the app ID


def test_osu_folder_can_be_chosen(tmp_path, monkeypatch):
    monkeypatch.setenv("XDG_DATA_HOME", str(tmp_path / "data"))
    monkeypatch.setenv("HOME", str(tmp_path / "home"))
    default = tmp_path / "data" / "osu"
    chosen = tmp_path / "games" / "osu"
    chosen.mkdir(parents=True)

    with pytest.raises(SkinError):
        gnome.set_osu_dir(chosen)  # nothing in it says it is osu!lazer's
    assert gnome.chosen_osu_dir() is None

    (chosen / "game.ini").write_text("GameplayCursorSize = 0.6\n")
    gnome.set_osu_dir(chosen)
    assert gnome.osu_dir() == chosen
    assert gnome.exports_dir() == chosen / "exports"
    assert gnome.game_cursor_size() == 0.6

    moved = tmp_path / "elsewhere"
    moved.mkdir()
    (chosen / "storage.ini").write_text(f"FullPath = {moved}\n")
    assert gnome.osu_dir() == moved  # the game's own pointer is still followed

    gnome.set_osu_dir(None)
    assert gnome.chosen_osu_dir() is None
    assert gnome.osu_dir() == default


def test_adding_a_skin_twice_is_refused_by_its_cursor_files(tmp_path, monkeypatch):
    source = library(tmp_path, monkeypatch)
    first = osk(source, {"cursor.png": png()}, "first.osk")
    again = osk(source, {"cursor.png": png()}, "same cursor, other name.osk")
    gnome.add_skin(first)
    assert gnome.skin_key(again) == gnome.skin_key(first) == gnome.library_skins()[0].key
    with pytest.raises(SkinError, match="already in the list"):
        gnome.add_skin(again)


def test_applying_the_same_skin_again_keeps_its_theme(tmp_path, desktop):
    skin = osk(tmp_path, {"cursor.png": png(40, 40)})
    gnome.apply_skin(skin, 1.0)
    theme = gnome.icons_dir() / desktop["cursor-theme"]
    cursor = theme / "cursors" / "left_ptr"
    written = cursor.stat().st_ino

    gnome.apply_skin(skin, 1.0)
    # Not written anew, the desktop may be reading the theme in use.
    assert gnome.icons_dir() / desktop["cursor-theme"] == theme
    assert cursor.stat().st_ino == written

    desktop["cursor-size"] = "48"  # the files hold the system size, so they change with it
    gnome.apply_skin(skin, 1.0)
    assert gnome.icons_dir() / desktop["cursor-theme"] != theme


def test_previews_are_drawn_once(tmp_path, monkeypatch):
    source = library(tmp_path, monkeypatch)
    gnome.add_skin(osk(source, {"cursor.png": png(), "cursortrail.png": png()}, "a.osk"))
    gnome._previews.clear()
    drawn = []
    preview = render.preview
    monkeypatch.setattr(render, "preview", lambda *args: drawn.append(1) or preview(*args))

    first = gnome.library_skins()
    second = gnome.library_skins()
    assert len(drawn) == 1
    assert first[0].preview_png == second[0].preview_png

    gnome.remove_skin(first[0].path)
    assert gnome.library_skins() == []
    assert gnome._previews == {}  # removed skins are forgotten


def test_going_back_with_a_broken_previous_file_uses_the_default(tmp_path, desktop, monkeypatch):
    gnome.apply_skin(osk(tmp_path, {"cursor.png": png(40, 40)}), 1.0)
    (gnome.data_dir() / "previous.json").write_text('{"size": 24}')  # the theme is missing
    reset_to = []
    monkeypatch.setattr(gnome, "_gsettings", lambda *args: reset_to.append(args) or "")

    gnome.reset()

    assert reset_to == [("reset", "org.gnome.desktop.interface", "cursor-theme")]
    assert not (gnome.data_dir() / "previous.json").exists()


def test_installing_clears_a_turned_off_extension_but_applying_doesnt(monkeypatch):
    settings = {
        "enabled-extensions": "@as []",
        "disabled-extensions": f"['other@example.com', '{gnome.EXTENSION_UUID}']",
    }

    def fake(*args):
        if args[0] == "get":
            return settings[args[2]]
        settings[args[2]] = args[3]
        return ""

    monkeypatch.setattr(gnome, "_gsettings", fake)
    gnome.enable_extension()  # applying a skin: turning it off by hand is respected
    assert gnome.EXTENSION_UUID in settings["disabled-extensions"]

    gnome.enable_extension(even_if_turned_off=True)  # what install.sh does
    assert settings["disabled-extensions"] == "['other@example.com']"
    assert settings["enabled-extensions"] == f"['{gnome.EXTENSION_UUID}']"
