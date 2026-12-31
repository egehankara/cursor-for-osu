<div align="center">

<img src="../data/icons/hicolor/scalable/apps/io.github.egehankara.CursorForOsu.svg" width="112" alt="Cursor for osu! icon">

# Cursor for osu!

**Kursor i smuga twojej skórki osu! na całym pulpicie Linuksa.**

GNOME · KDE Plasma · Wayland

[English](../README.md) · [Türkçe](README.tr.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · **Polski** · [日本語](README.ja.md) · [简体中文](README.zh-CN.md)

<img src="../data/screenshots/window-en.png" width="440" alt="Okno Cursor for osu! z listą skórek">

</div>

Cursor for osu! bierze kursor ze skórki osu! i robi z niego kursor myszy na całym pulpicie Linuksa:
w przeglądarce, w menedżerze plików i na samym pulpicie. **Smuga** za nim też się przenosi, więc
ruszanie myszą daje takie samo wrażenie jak w grze.

Dodaj do aplikacji plik `.osk` lub folder skórki i **kliknij ją, to wszystko**. Nie musisz niczego
rozpakowywać. Kursor ma ten sam rozmiar co w osu!lazer, a smuga zanika tak samo. Skórki, które
eksportujesz z osu!lazer, pojawiają się w aplikacji same, więc przełączanie między nimi to jedno
kliknięcie. osu! nie musi być otwarte ani nawet zainstalowane. Gdy zechcesz odzyskać dawny kursor,
wystarczy jeden przycisk.

> [!IMPORTANT]
> **Tylko Linux.** Potrzebujesz **GNOME 51** lub **KDE Plasma 6.6+** na **Waylandzie**.
> Na starszym GNOME kursor nadal działa, brakuje tylko smugi.
>
> Nie wiesz, co masz? Uruchom to w terminalu:
> - `echo $XDG_CURRENT_DESKTOP` wypisuje `GNOME` lub `KDE`.
> - `echo $XDG_SESSION_TYPE` wypisuje `wayland`. Jeśli widzisz `x11`, wybierz sesję Wayland na ekranie logowania.
> - `gnome-shell --version` lub `plasmashell --version` wypisuje twoją wersję.

## Instalacja

<details>
<summary><b>Pierwszy raz w terminalu?</b></summary>

Otwórz **Terminal** lub **Konsolę** w GNOME albo **Konsole** w KDE Plasma. Skopiuj polecenie, wklej je
przez **Ctrl+Shift+V** i naciśnij **Enter**. Polecenia zaczynające się od `sudo` pytają o hasło, a
podczas wpisywania nic się nie pojawia. To normalne.

</details>

### 1. Zainstaluj pakiety

Rozwiń swoją dystrybucję i uruchom **tylko polecenie dla swojego pulpitu**.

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
<summary><b>KDE Plasma na Fedorze, openSUSE lub innej dystrybucji</b></summary>

Smuga w KDE Plasma została sprawdzona na dystrybucjach opartych na Archu i na Kubuntu. Gdzie indziej
też powinna działać: uruchom powyższe polecenie GNOME dla swojej dystrybucji (aplikacja potrzebuje
tych pakietów także w KDE), a do tego zainstaluj **cmake**, **extra-cmake-modules**, **kompilator
C++** i **pliki deweloperskie KWin**. Jeśli czegoś brakuje, `install.sh` o tym powie, a kursor działa
nawet bez smugi.

</details>

### 2. Pobierz i zainstaluj aplikację

```sh
git clone https://github.com/egehankara/cursor-for-osu.git
cd cursor-for-osu
bash install.sh
```

> [!TIP]
> **Zachowaj folder `cursor-for-osu`.** Z niego wykonuje się aktualizacje.

### 3. Włącz smugę

**W GNOME:** wyloguj się i zaloguj ponownie jeden raz. To wszystko.

<details>
<summary>Nie możesz znaleźć wylogowania w GNOME? Oto polecenie do terminala. <b><i>GNOME KNOWS BEST.</i></b></summary>

```sh
gnome-session-quit
```

</details>

**W KDE Plasma:** wyloguj się i zaloguj ponownie jeden raz. To wszystko. Nie musisz niczego budować:
w kroku 2 `install.sh` już zbudował smugę dla twojej Plasmy i ją włączył, na to poszła ta minuta.

### 4. Wybierz skórkę

**Cursor for osu!** otwiera się sam po zakończeniu instalacji, a potem znajdziesz go wśród swoich
aplikacji. Dodaj skórkę i kliknij ją. Gotowe!

## Używanie

- **Dodawaj skórki** przyciskami **.osk** i **Folder** albo przeciągnij je na okno.
- **Kliknij kartę**, aby zastosować skórkę. **Prawy przycisk myszy** pozwala zmienić nazwę, otworzyć folder lub usunąć.
- **Zmień rozmiar** suwakiem albo kliknij liczbę i wpisz własną.
- **Ustawienia** na górze zawierają resztę: rozmiar z gry, zachowanie kursorów systemowych,
  obserwowanie eksportów osu!lazer i folder osu!lazer.

### Skąd wziąć skórki?

- **Z osu!lazer:** w ustawieniach skórek w grze wybierz skórkę i naciśnij **Export**, między
  **Rename** a **Delete**. Aplikacja sama przejmie eksport, nie musisz robić nic więcej. Skórek
  wbudowanych w grę nie da się wyeksportować.
- **Z internetu:** gracze udostępniają skórki jako pliki `.osk`, na forach osu! i na stronach ze
  skórkami. Szukaj „osu! skins”. Pobierz `.osk` i dodaj go przyciskiem **.osk**.

## Rozwiązywanie problemów

**Smuga się nie pojawia.**

- Czy po instalacji nastąpiło wylogowanie i ponowne zalogowanie? Smuga działa dopiero potem.
- **GNOME:** otwórz aplikację **Rozszerzenia** i sprawdź, czy **Cursor for osu! Trail** jest
  włączone. Smuga wymaga GNOME 51.
- **KDE Plasma:** otwórz **Ustawienia systemowe → Efekty pulpitu** i sprawdź, czy **Cursor for osu!
  Trail** jest włączony. Jeśli nie ma go na liście, uruchom ponownie `bash install.sh` w folderze
  `cursor-for-osu` i przeczytaj, co wypisze.
- **W sesji X11** nie ma smugi. Wybierz sesję Wayland na ekranie logowania.

**Smuga czasem znika.** To celowe: nie ma jej nad oknami pełnoekranowymi, gdy aplikacja ukrywa kursor,
a przy włączonej opcji **Zachowaj kursory systemowe** także za kursorami tekstu i zmiany rozmiaru.

## Aktualizacja

Aplikacja powie ci, gdy wyjdzie nowa wersja. Wtedy uruchom:

```sh
cd cursor-for-osu
git pull
bash install.sh
```

Wyloguj się i zaloguj ponownie, jeśli o to poprosi. W KDE Plasma smuga po aktualizacjach Plasmy buduje
się sama od nowa przy następnym logowaniu, więc zachowaj pakiety z kroku 1. Jeśli aplikacja została
zainstalowana w KDE Plasma, zanim smuga przeniosła się do folderu domowego, pierwsza aktualizacja raz
zapyta o hasło, aby usunąć starą kopię z folderu systemowego.

## Odinstalowanie

```sh
cursor-for-osu uninstall               # dodaj --keep-data, aby zachować skórki i ustawienia
```

Poprzedni kursor wraca, a smuga zostaje usunięta, zarówno w GNOME, jak i w KDE Plasma. Dodane przez
ciebie pliki skórek nigdy nie są ruszane. Potem możesz też usunąć folder `cursor-for-osu`.

## Więcej

<details>
<summary>Jak to działa</summary>

- **Kursor to prawdziwy motyw kursorów** wygenerowany ze skórki, a więc sprzętowy kursor o niskim
  opóźnieniu. Jego rozmiar odpowiada grze, łącznie ze Screen Scaling.
- **Smugę rysuje pulpit**: rozszerzenie GNOME Shell (`extension/`) lub efekt KWin (`kwin/`). Czasy
  zanikania, odstępy i mieszanie pochodzą z `CursorTrail` i `LegacyCursorTrail` w osu!lazer. Wyłącza
  się nad oknami pełnoekranowymi i gdy aplikacja ukrywa kursor.
- **Zachowaj kursory systemowe** zostawia kursory tekstu, zmiany rozmiaru, przesuwania, zakazu i
  krzyżyka poprzedniemu motywowi, zabarwione kolorami skórki.
- **Nieobsługiwane:** `CursorExpand` (motyw kursorów nie może reagować na kliknięcia) i obracające się
  skórki z `CursorRotate`, które są pokazywane nieruchomo.

</details>

<details>
<summary>Wiersz poleceń</summary>

```sh
cursor-for-osu add skin.osk             # dodaje skórki do listy, --exports dodaje te z osu!lazer
cursor-for-osu list                     # skórki z listy, * oznacza używaną
cursor-for-osu apply "My skin"          # po nazwie, wystarczy jej część, albo plik .osk
cursor-for-osu apply "My skin" --size 1.2
cursor-for-osu size 1.2                 # od 0.1 do 2.0, jak w grze
cursor-for-osu trail off                # lub on
cursor-for-osu system-cursors on        # zachowuje kursory tekstu, zmiany rozmiaru i podobne
cursor-for-osu rename "My skin" "New name"
cursor-for-osu remove "My skin"
cursor-for-osu reset                    # wraca do poprzedniego kursora
cursor-for-osu status
```

Wszystko działa bez otwierania okna. Aby zmieniać skórkę klawiszem, dodaj własny skrót w ustawieniach
klawiatury swojego pulpitu, podając pełną ścieżkę, na przykład
`/home/user/.local/bin/cursor-for-osu apply "My skin"`.

</details>

<details>
<summary>Języki</summary>

Aplikacja używa języka twojego pulpitu: English, Türkçe, Español, Português (Brasil), Deutsch, Français, Русский, Polski, 日本語, 简体中文. W innym języku uruchomisz ją przez
`LANGUAGE=de cursor-for-osu`. Tłumaczenia są w `osu_cursor/locale/`.

</details>

<details>
<summary>Współtworzenie i testy</summary>

```sh
python3 -m pytest
cmake -S kwin -B build && cmake --build build   # KWin trail and its tests
ctest --test-dir build --output-on-failure
```

Zobacz [CONTRIBUTING.md](../CONTRIBUTING.md) (po angielsku i turecku).

</details>

---

Obsługa KDE Plasma: [@MehmetAkifUgur](https://github.com/MehmetAkifUgur).
Narzędzie stworzone przez fanów, **niezrobione przez ppy ani osu! i niepowiązane z nimi**.
[Licencja MIT](../LICENSE). Zachowanie smugi zostało zaadaptowane z [osu!](https://github.com/ppy/osu)
(MIT, Copyright (c) ppy Pty Ltd), zobacz [THIRD-PARTY-NOTICES](../THIRD-PARTY-NOTICES).
Obrazów skórek nie wolno dodawać do tego repozytorium, należą do swoich twórców.
