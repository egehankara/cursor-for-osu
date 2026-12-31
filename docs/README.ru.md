<div align="center">

<img src="../data/icons/hicolor/scalable/apps/io.github.egehankara.CursorForOsu.svg" width="112" alt="Cursor for osu! icon">

# Cursor for osu!

**Курсор и шлейф вашего скина osu! на всём рабочем столе Linux.**

GNOME · KDE Plasma · Wayland

[English](../README.md) · [Türkçe](README.tr.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · **Русский** · [Polski](README.pl.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md)

<img src="../data/screenshots/window-en.png" width="440" alt="Окно Cursor for osu! со списком скинов">

</div>

Cursor for osu! берёт курсор из скина osu! и делает его курсором мыши на всём рабочем столе Linux:
в браузере, в файловом менеджере и на самом рабочем столе. **Шлейф** за ним тоже переносится, так
что мышь ощущается как в игре.

Добавьте в приложение файл `.osk` или папку скина и **нажмите на него, это всё**. Распаковывать
ничего не нужно. Размер курсора такой же, как в osu!lazer, и шлейф исчезает так же. Скины, которые вы
экспортируете из osu!lazer, появляются в приложении сами, поэтому переключаться между ними можно
одним нажатием. osu! не обязательно должна быть открыта или даже установлена. Вернуть прежний курсор
можно одной кнопкой.

> [!IMPORTANT]
> **Только для Linux.** Нужен **GNOME 51** или **KDE Plasma 6.6+** на **Wayland**.
> На более старом GNOME курсор всё равно работает, нет только шлейфа.
>
> Не знаете, что у вас? Выполните в терминале:
> - `echo $XDG_CURRENT_DESKTOP` выведет `GNOME` или `KDE`.
> - `echo $XDG_SESSION_TYPE` выведет `wayland`. Если там `x11`, выберите сеанс Wayland на экране входа.
> - `gnome-shell --version` или `plasmashell --version` выведет вашу версию.

## Установка

<details>
<summary><b>Впервые в терминале?</b></summary>

Откройте **Терминал** или **Консоль** в GNOME, **Konsole** в KDE Plasma. Скопируйте команду,
вставьте её через **Ctrl+Shift+V** и нажмите **Enter**. Команды, начинающиеся с `sudo`, спрашивают
пароль, и при вводе ничего не отображается. Это нормально.

</details>

### 1. Установите пакеты

Раскройте свой дистрибутив и выполните **только команду для своего рабочего стола**.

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
<summary><b>KDE Plasma в Fedora, openSUSE или другом дистрибутиве</b></summary>

Шлейф в KDE Plasma проверен на дистрибутивах на основе Arch и на Kubuntu. В других он тоже должен
работать: выполните команду GNOME для своего дистрибутива выше (эти пакеты нужны приложению и в KDE),
а также установите **cmake**, **extra-cmake-modules**, **компилятор C++** и **файлы разработки
KWin**. Если чего-то не хватает, `install.sh` об этом скажет, а курсор работает и без шлейфа.

</details>

### 2. Скачайте и установите приложение

```sh
git clone https://github.com/egehankara/cursor-for-osu.git
cd cursor-for-osu
bash install.sh
```

> [!TIP]
> **Не удаляйте папку `cursor-for-osu`.** Обновления выполняются из неё.

### 3. Включите шлейф

**В GNOME:** один раз выйдите из сеанса и войдите снова. Это всё.

<details>
<summary>Не можете найти выход из сеанса в GNOME? Вот команда для терминала. <b><i>GNOME KNOWS BEST.</i></b></summary>

```sh
gnome-session-quit
```

</details>

**В KDE Plasma:** один раз выйдите из сеанса и войдите снова. Это всё. Собирать ничего не нужно:
на шаге 2 `install.sh` уже собрал шлейф для вашей Plasma и включил его, на это и ушла та минута.

### 4. Выберите скин

**Cursor for osu!** откроется сам, когда установка завершится, а потом будет среди ваших приложений.
Добавьте скин и нажмите на него. Готово!

## Использование

- **Добавляйте скины** кнопками **.osk** и **Папка** или перетаскивайте их в окно.
- **Нажмите на карточку**, чтобы применить скин. **Правая кнопка мыши**: переименовать, открыть папку или удалить.
- **Меняйте размер** ползунком или нажмите на число и введите своё.
- В **Настройках** вверху остальное: размер из игры, сохранение системных курсоров, слежение за
  экспортами osu!lazer и папка osu!lazer.

### Где взять скины?

- **Из osu!lazer:** в настройках скинов игры выберите скин и нажмите **Export**, между **Rename** и
  **Delete**. Приложение само подхватит экспорт, больше ничего делать не нужно. Собственные скины
  игры экспортировать нельзя.
- **Из интернета:** игроки делятся скинами в виде файлов `.osk` на форумах osu! и на сайтах со
  скинами. Ищите «osu! skins». Скачайте `.osk` и добавьте его кнопкой **.osk**.

## Решение проблем

**Шлейф не появляется.**

- Вы выходили из сеанса и входили снова после установки? Шлейф начинает работать только после этого.
- **GNOME:** откройте приложение **Расширения** и проверьте, что **Cursor for osu! Trail** включено.
  Для шлейфа нужен GNOME 51.
- **KDE Plasma:** откройте **Параметры системы → Эффекты рабочего стола** и проверьте, что **Cursor
  for osu! Trail** включён. Если его нет в списке, снова выполните `bash install.sh` в папке
  `cursor-for-osu` и прочитайте, что он выведет.
- **В сеансе X11** шлейфа нет. Выберите сеанс Wayland на экране входа.

**Шлейф иногда пропадает.** Так задумано: его нет над полноэкранными окнами, пока приложение скрывает
курсор, а при включённом параметре **Сохранять системные курсоры** и за курсорами текста и изменения
размера.

## Обновление

Приложение сообщит, когда выйдет новая версия. Тогда выполните:

```sh
cd cursor-for-osu
git pull
bash install.sh
```

Выйдите из сеанса и войдите снова, если вас об этом попросят. В KDE Plasma шлейф сам пересобирается
после обновлений Plasma при следующем входе, поэтому не удаляйте пакеты из шага 1. Если вы установили
приложение в KDE Plasma до того, как шлейф переехал в домашнюю папку, первое обновление один раз
спросит пароль, чтобы удалить старую копию из системной папки.

## Удаление

```sh
cursor-for-osu uninstall               # добавьте --keep-data, чтобы сохранить скины и настройки
```

Прежний курсор вернётся, а шлейф будет удалён, как в GNOME, так и в KDE Plasma. Файлы скинов, которые
вы добавляли, никогда не изменяются. После этого можно удалить и папку `cursor-for-osu`.

## Подробнее

<details>
<summary>Как это работает</summary>

- **Курсор — это настоящая тема курсоров**, созданная из скина, то есть аппаратный курсор с низкой
  задержкой. Его размер совпадает с игровым, включая Screen Scaling.
- **Шлейф рисует рабочий стол**: расширение GNOME Shell (`extension/`) или эффект KWin (`kwin/`).
  Время исчезновения, интервалы и смешивание взяты из `CursorTrail` и `LegacyCursorTrail` в
  osu!lazer. Он отключается над полноэкранными окнами и пока приложение скрывает курсор.
- **Сохранять системные курсоры** оставляет курсоры текста, изменения размера, перемещения, запрета и
  перекрестие вашей прежней теме, окрашивая их в цвета скина.
- **Не поддерживается:** `CursorExpand` (тема курсоров не может реагировать на нажатия) и вращающиеся
  скины с `CursorRotate`, они показываются неподвижными.

</details>

<details>
<summary>Командная строка</summary>

```sh
cursor-for-osu add skin.osk             # добавить скины в список, --exports добавит скины из osu!lazer
cursor-for-osu list                     # скины из списка, * отмечает используемый
cursor-for-osu apply "My skin"          # по названию, хватит и части, или файл .osk
cursor-for-osu apply "My skin" --size 1.2
cursor-for-osu size 1.2                 # от 0.1 до 2.0, как в игре
cursor-for-osu trail off                # или on
cursor-for-osu system-cursors on        # сохранять курсоры текста, изменения размера и подобные
cursor-for-osu rename "My skin" "New name"
cursor-for-osu remove "My skin"
cursor-for-osu reset                    # вернуть прежний курсор
cursor-for-osu status
```

Всё работает без открытия окна. Чтобы менять скин клавишей, добавьте в настройках клавиатуры рабочего
стола своё сочетание с полным путём, например
`/home/user/.local/bin/cursor-for-osu apply "My skin"`.

</details>

<details>
<summary>Языки</summary>

Приложение использует язык рабочего стола: English, Türkçe, Español, Português (Brasil), Deutsch, Français, Русский, Polski, 日本語, 简体中文. Запустить на другом языке:
`LANGUAGE=de cursor-for-osu`. Переводы лежат в `osu_cursor/locale/`.

</details>

<details>
<summary>Участие и тесты</summary>

```sh
python3 -m pytest
cmake -S kwin -B build && cmake --build build   # KWin trail and its tests
ctest --test-dir build --output-on-failure
```

См. [CONTRIBUTING.md](../CONTRIBUTING.md) (на английском и турецком).

</details>

---

Поддержка KDE Plasma: [@MehmetAkifUgur](https://github.com/MehmetAkifUgur).
Фанатский инструмент, **не создан ppy или osu! и не связан с ними**.
[Лицензия MIT](../LICENSE). Поведение шлейфа адаптировано из [osu!](https://github.com/ppy/osu)
(MIT, Copyright (c) ppy Pty Ltd), см. [THIRD-PARTY-NOTICES](../THIRD-PARTY-NOTICES).
Изображения скинов нельзя добавлять в этот репозиторий, они принадлежат своим создателям.
