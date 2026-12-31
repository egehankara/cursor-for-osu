<div align="center">

<img src="../data/icons/hicolor/scalable/apps/io.github.egehankara.CursorForOsu.svg" width="112" alt="Cursor for osu! icon">

# Cursor for osu!

**Cursor und Trail deines osu!-Skins, auf deinem ganzen Linux-Desktop.**

GNOME · KDE Plasma · Wayland

[English](../README.md) · [Türkçe](README.tr.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md) · **Deutsch** · [Français](README.fr.md) · [Русский](README.ru.md) · [Polski](README.pl.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md)

<img src="../data/screenshots/window-en.png" width="440" alt="Das Fenster von Cursor for osu! mit einer Liste von Skins">

</div>

Cursor for osu! nimmt den Cursor aus einem osu!-Skin und macht ihn überall auf deinem Linux-Desktop
zu deinem Mauszeiger: im Browser, im Dateimanager und auf dem Desktop selbst. Der **Trail** dahinter
kommt mit, die Maus fühlt sich also an wie im Spiel.

Füge der App die `.osk`-Datei oder den Ordner eines Skins hinzu und **klicke ihn an, das ist alles**.
Entpacken musst du nichts. Der Cursor ist so groß wie in osu!lazer und der Trail verblasst genauso.
Skins, die du aus osu!lazer exportierst, erscheinen von selbst in der App, ein Wechsel ist also nur
ein Klick. osu! muss weder offen noch überhaupt installiert sein. Möchtest du deinen alten Cursor
zurück, genügt ein Knopf.

> [!IMPORTANT]
> **Nur für Linux.** Du brauchst **GNOME 51** oder **KDE Plasma 6.6+**, unter **Wayland**.
> Auf einem älteren GNOME funktioniert der Cursor trotzdem, nur der Trail nicht.
>
> Nicht sicher, was du hast? Führe das in einem Terminal aus:
> - `echo $XDG_CURRENT_DESKTOP` zeigt `GNOME` oder `KDE`.
> - `echo $XDG_SESSION_TYPE` zeigt `wayland`. Steht dort `x11`, wähle im Anmeldebildschirm eine Wayland-Sitzung.
> - `gnome-shell --version` oder `plasmashell --version` zeigt deine Version.

## Installation

<details>
<summary><b>Noch nie ein Terminal benutzt?</b></summary>

Öffne **Terminal** oder **Konsole** unter GNOME, **Konsole** unter KDE Plasma. Kopiere einen Befehl,
füge ihn mit **Strg+Umschalt+V** ein und drücke **Enter**. Befehle, die mit `sudo` beginnen, fragen
nach deinem Passwort, und beim Tippen erscheint nichts. Das ist normal.

</details>

### 1. Pakete installieren

Klappe deine Distribution auf und führe **nur den Befehl für deinen Desktop** aus.

<details>
<summary><b>Arch, CachyOS, Manjaro</b></summary>

GNOME:

```sh
sudo pacman -S --needed git python python-pillow python-gobject libadwaita
```

KDE Plasma:

```sh
sudo pacman -S --needed git python python-pillow python-gobject libadwaita plasma-workspace libkscreen kwin extra-cmake-modules cmake base-devel vulkan-headers
```

</details>

<details>
<summary><b>Ubuntu, Debian, Kubuntu</b></summary>

GNOME:

```sh
sudo apt install git python3 python3-pil python3-gi gir1.2-adw-1
```

KDE Plasma (Kubuntu):

```sh
sudo apt install git python3 python3-pil python3-gi gir1.2-adw-1 plasma-workspace libkscreen-bin kwin-dev extra-cmake-modules cmake g++ pkgconf libwayland-dev libdrm-dev
```

</details>

<details>
<summary><b>Fedora</b> (GNOME)</summary>

```sh
sudo dnf install git python3 python3-pillow python3-gobject libadwaita
```

</details>

<details>
<summary><b>openSUSE</b> (GNOME)</summary>

```sh
sudo zypper install git python3 python3-Pillow python3-gobject typelib-1_0-Adw-1
```

</details>

<details>
<summary><b>KDE Plasma auf Fedora, openSUSE oder einer anderen Distribution</b></summary>

Der Trail unter KDE Plasma wurde auf Arch-basierten Distributionen und Kubuntu getestet. Anderswo
sollte er auch funktionieren: Führe oben den GNOME-Befehl deiner Distribution aus (die App braucht
diese Pakete auch unter KDE) und installiere dazu **cmake**, **extra-cmake-modules**, einen
**C++-Compiler** und die **Entwicklungsdateien von KWin**. Fehlt etwas, sagt es dir `install.sh`,
und der Cursor funktioniert auch ohne den Trail.

</details>

### 2. App herunterladen und installieren

```sh
git clone https://github.com/egehankara/cursor-for-osu.git
cd cursor-for-osu
bash install.sh
```

> [!TIP]
> **Behalte den Ordner `cursor-for-osu`.** Aktualisiert wird von dort aus.

### 3. Trail einschalten

**Unter GNOME:** Melde dich einmal ab und wieder an. Das ist alles.

<details>
<summary>Du findest das Abmelden in GNOME nicht? Hier ist der Terminalbefehl. <b><i>GNOME KNOWS BEST.</i></b></summary>

```sh
gnome-session-quit
```

</details>

**Unter KDE Plasma:** Melde dich einmal ab und wieder an. Das ist alles. Bauen musst du nichts:
`install.sh` hat den Trail in Schritt 2 schon für dein Plasma gebaut und eingeschaltet, dafür war die
eine Minute.

### 4. Skin auswählen

**Cursor for osu!** öffnet sich nach der Installation von selbst und steht danach bei deinen
Anwendungen. Füge einen Skin hinzu und klicke ihn an. Fertig!

## Benutzung

- **Skins hinzufügen** mit den Knöpfen **.osk** und **Ordner**, oder zieh sie auf das Fenster.
- **Klicke auf eine Karte**, um sie anzuwenden. **Rechtsklick** zum Umbenennen, Öffnen des Ordners oder Entfernen.
- **Ändere die Größe** mit dem Regler, oder klicke auf die Zahl und gib eine ein.
- Unter **Einstellungen** oben findest du den Rest: die Größe aus dem Spiel, System-Cursor behalten,
  osu!lazer-Exporte beobachten und den osu!lazer-Ordner.

### Woher bekomme ich Skins?

- **Aus osu!lazer:** Wähle in den Skin-Einstellungen des Spiels den Skin und drücke **Export**,
  zwischen **Rename** und **Delete**. Die App übernimmt den Export von selbst, mehr musst du nicht
  tun. Die eigenen Skins des Spiels lassen sich nicht exportieren.
- **Aus dem Internet:** Spieler teilen ihre Skins als `.osk`-Dateien, in den osu!-Foren und auf
  Skin-Seiten. Suche nach „osu! skins“. Lade die `.osk` herunter und füge sie mit dem Knopf **.osk** hinzu.

## Problemlösung

**Der Trail erscheint nicht.**

- Hast du dich nach der Installation ab- und wieder angemeldet? Der Trail startet erst danach.
- **GNOME:** Öffne die App **Erweiterungen** und prüfe, ob **Cursor for osu! Trail** eingeschaltet
  ist. Der Trail braucht GNOME 51.
- **KDE Plasma:** Öffne **Systemeinstellungen → Arbeitsflächeneffekte** und prüfe, ob **Cursor for
  osu! Trail** eingeschaltet ist. Fehlt er in der Liste, führe im Ordner `cursor-for-osu` noch einmal
  `bash install.sh` aus und lies, was es ausgibt.
- **In einer X11-Sitzung** gibt es keinen Trail. Wähle im Anmeldebildschirm eine Wayland-Sitzung.

**Der Trail verschwindet manchmal.** Das ist Absicht: Es gibt keinen Trail über Vollbildfenstern,
während eine App den Cursor versteckt und, wenn **System-Cursor behalten** eingeschaltet ist, hinter
den Text- und Größenänderungs-Cursorn.

## Aktualisieren

Die App sagt dir, wenn eine neue Version da ist. Führe dann aus:

```sh
cd cursor-for-osu
git pull
bash install.sh
```

Melde dich ab und wieder an, wenn es dir gesagt wird. Unter KDE Plasma wird der Trail nach
Plasma-Updates bei der nächsten Anmeldung von selbst neu gebaut, behalte also die Pakete aus Schritt 1.
Hast du unter KDE Plasma installiert, bevor der Trail in deinen persönlichen Ordner umgezogen ist,
fragt das erste Update einmal nach deinem Passwort, um die alte Kopie aus dem Systemordner zu entfernen.

## Deinstallieren

```sh
cursor-for-osu uninstall               # mit --keep-data bleiben deine Skins und Einstellungen
```

Dein vorheriger Cursor kommt zurück und der Trail wird entfernt, unter GNOME wie unter KDE Plasma.
Die Skin-Dateien, die du hinzugefügt hast, werden nie angerührt. Danach kannst du auch den Ordner
`cursor-for-osu` löschen.

## Mehr

<details>
<summary>So funktioniert es</summary>

- **Der Cursor ist ein echtes Cursor-Design**, das aus dem Skin erzeugt wird, also der
  Hardware-Cursor mit niedriger Latenz. Seine Größe entspricht dem Spiel, Screen Scaling inbegriffen.
- **Den Trail zeichnet der Desktop**: eine GNOME-Shell-Erweiterung (`extension/`) oder ein
  KWin-Effekt (`kwin/`). Ausblendzeiten, Abstände und Überblendung stammen aus `CursorTrail` und
  `LegacyCursorTrail` von osu!lazer. Über Vollbildfenstern und während eine App den Cursor versteckt,
  schaltet er sich ab.
- **System-Cursor behalten** überlässt die Cursor für Text, Größe ändern, Verschieben, Nicht erlaubt
  und Fadenkreuz deinem vorherigen Design, eingefärbt in den Farben des Skins.
- **Nicht unterstützt:** `CursorExpand` (ein Cursor-Design kann nicht auf Klicks reagieren) und
  drehende Skins mit `CursorRotate`, die stillstehend gezeigt werden.

</details>

<details>
<summary>Kommandozeile</summary>

```sh
cursor-for-osu add skin.osk             # Skins zur Liste hinzufügen, --exports nimmt die aus osu!lazer
cursor-for-osu list                     # die Skins in der Liste, * ist der benutzte
cursor-for-osu apply "My skin"          # nach Name, ein Teil genügt, oder eine .osk-Datei
cursor-for-osu apply "My skin" --size 1.2
cursor-for-osu size 1.2                 # 0.1 bis 2.0, wie im Spiel
cursor-for-osu trail off                # oder on
cursor-for-osu system-cursors on        # Text-, Größen- und ähnliche Cursor behalten
cursor-for-osu rename "My skin" "New name"
cursor-for-osu remove "My skin"
cursor-for-osu reset                    # zurück zum vorherigen Cursor
cursor-for-osu status
```

Alles funktioniert, ohne das Fenster zu öffnen. Um den Skin per Taste zu wechseln, lege in den
Tastatureinstellungen deines Desktops ein eigenes Tastenkürzel mit dem vollen Pfad an, etwa
`/home/name/.local/bin/cursor-for-osu apply "My skin"`.

</details>

<details>
<summary>Sprachen</summary>

Die App folgt der Sprache deines Desktops: English, Türkçe, Español, Português (Brasil), Deutsch, Français, Русский, Polski, 日本語, 简体中文. In einer anderen startest du sie mit
`LANGUAGE=fr cursor-for-osu`. Die Übersetzungen liegen in `osu_cursor/locale/`.

</details>

<details>
<summary>Mitmachen und Tests</summary>

```sh
python3 -m pytest
cmake -S kwin -B build && cmake --build build   # KWin trail and its tests
ctest --test-dir build --output-on-failure
```

Siehe [CONTRIBUTING.md](../CONTRIBUTING.md) (auf Englisch und Türkisch).

</details>

---

KDE-Plasma-Unterstützung von [@MehmetAkifUgur](https://github.com/MehmetAkifUgur).
Ein Fanprojekt, **nicht von ppy oder osu! erstellt und nicht mit ihnen verbunden**.
[MIT-Lizenz](../LICENSE). Das Verhalten des Trails ist aus [osu!](https://github.com/ppy/osu) übernommen
(MIT, Copyright (c) ppy Pty Ltd), siehe [THIRD-PARTY-NOTICES](../THIRD-PARTY-NOTICES).
Skin-Bilder dürfen nicht in dieses Repository, sie gehören ihren Erstellern.
