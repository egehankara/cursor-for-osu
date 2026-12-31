<div align="center">

<img src="../data/icons/hicolor/scalable/apps/io.github.egehankara.CursorForOsu.svg" width="112" alt="Cursor for osu! icon">

# Cursor for osu!

**El cursor y la estela de tu skin de osu!, en todo tu escritorio Linux.**

GNOME · KDE Plasma · Wayland

[English](../README.md) · [Türkçe](README.tr.md) · **Español** · [Português (Brasil)](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [Polski](README.pl.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md)

<img src="../data/screenshots/window-en.png" width="440" alt="La ventana de Cursor for osu! con una lista de skins">

</div>

Cursor for osu! toma el cursor de una skin de osu! y lo convierte en el cursor de tu ratón en todo
tu escritorio Linux: en el navegador, en el gestor de archivos y en el propio escritorio. La
**estela** que lo sigue también viene incluida, así que mover el ratón se siente como en el juego.

Añade a la aplicación el archivo `.osk` o la carpeta de una skin y **haz clic en ella, eso es todo**.
No hace falta descomprimir nada. El cursor tiene el mismo tamaño que en osu!lazer y la estela se
desvanece igual. Las skins que exportas desde osu!lazer aparecen solas en la aplicación, así que
cambiar de una a otra es un clic. osu! no tiene que estar abierto, ni siquiera instalado. Cuando
quieras recuperar tu cursor anterior, basta con un botón.

> [!IMPORTANT]
> **Solo para Linux.** Necesitas **GNOME 51** o **KDE Plasma 6.6+**, en **Wayland**.
> En un GNOME más antiguo el cursor funciona igualmente, solo falta la estela.
>
> ¿No sabes qué tienes? Ejecuta esto en una terminal:
> - `echo $XDG_CURRENT_DESKTOP` muestra `GNOME` o `KDE`.
> - `echo $XDG_SESSION_TYPE` muestra `wayland`. Si dice `x11`, elige una sesión Wayland en la pantalla de inicio de sesión.
> - `gnome-shell --version` o `plasmashell --version` muestra tu versión.

## Instalación

<details>
<summary><b>¿No has usado nunca la terminal?</b></summary>

Abre **Terminal** o **Consola** en GNOME, **Konsole** en KDE Plasma. Copia un comando, pégalo con
**Ctrl+Mayús+V** y pulsa **Intro**. Los comandos que empiezan por `sudo` piden tu contraseña, y no
se ve nada mientras la escribes. Es normal.

</details>

### 1. Instala los paquetes

Abre tu distribución y ejecuta **solo el comando de tu escritorio**.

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
<summary><b>KDE Plasma en Fedora, openSUSE u otra distribución</b></summary>

La estela en KDE Plasma se ha probado en distribuciones basadas en Arch y en Kubuntu. En otras
también debería funcionar: instala el comando de GNOME de tu distribución que aparece arriba (la
aplicación también necesita esos paquetes en KDE), más **cmake**, **extra-cmake-modules**, un
**compilador de C++** y los **archivos de desarrollo de KWin**. Si falta algo, `install.sh` te lo
dice, y el cursor funciona incluso sin la estela.

</details>

### 2. Descarga e instala la aplicación

```sh
git clone https://github.com/egehankara/cursor-for-osu.git
cd cursor-for-osu
bash install.sh
```

> [!TIP]
> **Conserva la carpeta `cursor-for-osu`.** Las actualizaciones se hacen desde ella.

### 3. Activa la estela

**En GNOME:** cierra la sesión y vuelve a iniciarla una vez. Eso es todo.

<details>
<summary>¿No encuentras la opción de cerrar sesión en GNOME? Este es el comando para la terminal. <b><i>GNOME KNOWS BEST.</i></b></summary>

```sh
gnome-session-quit
```

</details>

**En KDE Plasma:** cierra la sesión y vuelve a iniciarla una vez. Eso es todo. No tienes que
compilar nada: `install.sh`, en el paso 2, ya compiló la estela para tu Plasma y la activó, en eso
se fue ese minuto.

### 4. Elige una skin

**Cursor for osu!** se abre solo al terminar la instalación, y después lo tienes entre tus
aplicaciones. Añade una skin y haz clic en ella. ¡Listo!

## Uso

- **Añade skins** con los botones **.osk** y **Carpeta**, o arrástralas a la ventana.
- **Haz clic en una tarjeta** para aplicarla. **Clic derecho** para cambiarle el nombre, abrir su carpeta o quitarla.
- **Cambia el tamaño** con el deslizador, o haz clic en el número y escribe uno.
- **Ajustes**, arriba, contiene lo demás: el tamaño del juego, mantener los cursores del sistema,
  vigilar las exportaciones de osu!lazer y la carpeta de osu!lazer.

### ¿Dónde consigo skins?

- **Desde osu!lazer:** en los ajustes de skins del juego, elige la skin y pulsa **Export**, entre
  **Rename** y **Delete**. La aplicación recoge la exportación sola, no tienes que hacer nada más.
  Las skins propias del juego no se pueden exportar.
- **Desde internet:** los jugadores comparten sus skins como archivos `.osk`, en los foros de osu! y
  en webs de skins. Busca «osu! skins». Descarga el `.osk` y añádelo con el botón **.osk**.

## Solución de problemas

**La estela no aparece.**

- ¿Cerraste la sesión y volviste a iniciarla después de instalar? La estela solo empieza a funcionar entonces.
- **GNOME:** abre la aplicación **Extensiones** y comprueba que **Cursor for osu! Trail** está
  activada. La estela necesita GNOME 51.
- **KDE Plasma:** abre **Preferencias del sistema → Efectos del escritorio** y comprueba que
  **Cursor for osu! Trail** está activado. Si no aparece, ejecuta otra vez `bash install.sh` en la
  carpeta `cursor-for-osu` y lee lo que dice.
- **En una sesión X11** no hay estela. Elige una sesión Wayland en la pantalla de inicio de sesión.

**La estela desaparece a veces.** Es a propósito: no hay estela sobre las ventanas a pantalla
completa, mientras una aplicación oculta el cursor ni, con **Mantener los cursores del sistema**
activado, tras los cursores de texto y de cambio de tamaño.

## Actualización

La aplicación te avisa cuando sale una versión nueva. Entonces ejecuta:

```sh
cd cursor-for-osu
git pull
bash install.sh
```

Cierra la sesión y vuelve a iniciarla si te lo pide. En KDE Plasma la estela se vuelve a compilar
sola tras las actualizaciones de Plasma, en el siguiente inicio de sesión, así que mantén instalados
los paquetes del paso 1. Si instalaste en KDE Plasma antes de que la estela pasara a tu carpeta
personal, la primera actualización pide tu contraseña una vez, para quitar la copia antigua de la
carpeta del sistema.

## Desinstalación

```sh
cursor-for-osu uninstall               # añade --keep-data para conservar tus skins y ajustes
```

Vuelve tu cursor anterior y se quita la estela, tanto en GNOME como en KDE Plasma. Los archivos de
skin que añadiste no se tocan nunca. Después también puedes borrar la carpeta `cursor-for-osu`.

## Más

<details>
<summary>Cómo funciona</summary>

- **El cursor es un tema de cursores real** generado a partir de la skin, es decir, el cursor por
  hardware de baja latencia. Su tamaño coincide con el del juego, incluido Screen Scaling.
- **La estela la dibuja el escritorio**: una extensión de GNOME Shell (`extension/`) o un efecto de
  KWin (`kwin/`). Los tiempos de desvanecimiento, el espaciado y la mezcla vienen de `CursorTrail` y
  `LegacyCursorTrail` de osu!lazer. Se apaga sobre las ventanas a pantalla completa y mientras una
  aplicación oculta el cursor.
- **Mantener los cursores del sistema** deja los cursores de texto, cambio de tamaño, mover, no
  permitido y cruz a tu tema anterior, teñidos con los colores de la skin.
- **No compatible:** `CursorExpand` (un tema de cursores no puede reaccionar a los clics) y las skins
  con `CursorRotate` giratorio, que se muestran quietas.

</details>

<details>
<summary>Línea de comandos</summary>

```sh
cursor-for-osu add skin.osk             # añade skins a la lista, --exports añade las de osu!lazer
cursor-for-osu list                     # las skins de la lista, * es la que está en uso
cursor-for-osu apply "My skin"          # por nombre, basta una parte, o un archivo .osk
cursor-for-osu apply "My skin" --size 1.2
cursor-for-osu size 1.2                 # de 0.1 a 2.0, como en el juego
cursor-for-osu trail off                # u on
cursor-for-osu system-cursors on        # mantiene los cursores de texto, cambio de tamaño y similares
cursor-for-osu rename "My skin" "New name"
cursor-for-osu remove "My skin"
cursor-for-osu reset                    # vuelve al cursor anterior
cursor-for-osu status
```

Todo funciona sin abrir la ventana. Para cambiar de skin con una tecla, añade un atajo personalizado
en los ajustes de teclado de tu escritorio con la ruta completa, por ejemplo
`/home/usuario/.local/bin/cursor-for-osu apply "My skin"`.

</details>

<details>
<summary>Idiomas</summary>

La aplicación sigue el idioma de tu escritorio: English, Türkçe, Español, Português (Brasil), Deutsch, Français, Русский, Polski, 日本語, 简体中文. Ábrela en otro con
`LANGUAGE=de cursor-for-osu`. Las traducciones están en `osu_cursor/locale/`.

</details>

<details>
<summary>Contribuir y pruebas</summary>

```sh
python3 -m pytest
cmake -S kwin -B build && cmake --build build   # KWin trail and its tests
ctest --test-dir build --output-on-failure
```

Consulta [CONTRIBUTING.md](../CONTRIBUTING.md) (en inglés y turco).

</details>

---

Compatibilidad con KDE Plasma por [@MehmetAkifUgur](https://github.com/MehmetAkifUgur).
Una herramienta hecha por fans, **no creada por ppy ni osu! ni afiliada a ellos**.
[Licencia MIT](../LICENSE). El comportamiento de la estela está adaptado de [osu!](https://github.com/ppy/osu)
(MIT, Copyright (c) ppy Pty Ltd), consulta [THIRD-PARTY-NOTICES](../THIRD-PARTY-NOTICES).
No se deben añadir imágenes de skins a este repositorio, pertenecen a sus creadores.
