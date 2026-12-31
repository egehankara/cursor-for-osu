<div align="center">

<img src="../data/icons/hicolor/scalable/apps/io.github.egehankara.CursorForOsu.svg" width="112" alt="Cursor for osu! icon">

# Cursor for osu!

**Le curseur et la traînée de votre skin osu!, sur tout votre bureau Linux.**

GNOME · KDE Plasma · Wayland

[English](../README.md) · [Türkçe](README.tr.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md) · [Deutsch](README.de.md) · **Français** · [Русский](README.ru.md) · [Polski](README.pl.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md)

<img src="../data/screenshots/window-en.png" width="440" alt="La fenêtre de Cursor for osu! avec une liste de skins">

</div>

Cursor for osu! prend le curseur d'un skin osu! et en fait le curseur de votre souris partout sur
votre bureau Linux : dans le navigateur, dans le gestionnaire de fichiers et sur le bureau lui-même.
La **traînée** qui le suit vient avec, la souris donne donc la même sensation que dans le jeu.

Ajoutez le fichier `.osk` ou le dossier d'un skin à l'application et **cliquez dessus, c'est tout**.
Pas besoin de décompresser quoi que ce soit. Le curseur a la même taille que dans osu!lazer et la
traînée s'estompe de la même façon. Les skins que vous exportez depuis osu!lazer apparaissent
d'eux-mêmes dans l'application, passer de l'un à l'autre prend donc un clic. osu! n'a pas besoin d'être
ouvert, ni même installé. Pour retrouver votre ancien curseur, un bouton suffit.

> [!IMPORTANT]
> **Linux uniquement.** Il vous faut **GNOME 51** ou **KDE Plasma 6.6+**, sous **Wayland**.
> Sur un GNOME plus ancien, le curseur fonctionne quand même, seule la traînée manque.
>
> Vous ne savez pas ce que vous avez ? Lancez ceci dans un terminal :
> - `echo $XDG_CURRENT_DESKTOP` affiche `GNOME` ou `KDE`.
> - `echo $XDG_SESSION_TYPE` affiche `wayland`. S'il affiche `x11`, choisissez une session Wayland sur l'écran de connexion.
> - `gnome-shell --version` ou `plasmashell --version` affiche votre version.

## Installation

<details>
<summary><b>Vous découvrez le terminal ?</b></summary>

Ouvrez **Terminal** ou **Console** sous GNOME, **Konsole** sous KDE Plasma. Copiez une commande,
collez-la avec **Ctrl+Maj+V** et appuyez sur **Entrée**. Les commandes qui commencent par `sudo`
demandent votre mot de passe, et rien ne s'affiche pendant que vous le tapez. C'est normal.

</details>

### 1. Installer les paquets

Ouvrez votre distribution et lancez **uniquement la commande de votre bureau**.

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
<summary><b>KDE Plasma sur Fedora, openSUSE ou une autre distribution</b></summary>

La traînée sous KDE Plasma a été testée sur des distributions basées sur Arch et sur Kubuntu.
Ailleurs, elle devrait marcher aussi : lancez la commande GNOME de votre distribution ci-dessus
(l'application a besoin de ces paquets sous KDE aussi), et ajoutez **cmake**,
**extra-cmake-modules**, un **compilateur C++** et les **fichiers de développement de KWin**. S'il
manque quelque chose, `install.sh` vous le dit, et le curseur fonctionne même sans la traînée.

</details>

### 2. Télécharger et installer l'application

```sh
git clone https://github.com/egehankara/cursor-for-osu.git
cd cursor-for-osu
bash install.sh
```

> [!TIP]
> **Gardez le dossier `cursor-for-osu`.** Les mises à jour se font depuis celui-ci.

### 3. Activer la traînée

**Sous GNOME :** déconnectez-vous et reconnectez-vous une fois. C'est tout.

<details>
<summary>Vous ne trouvez pas comment vous déconnecter de GNOME ? Voici la commande. <b><i>GNOME KNOWS BEST.</i></b></summary>

```sh
gnome-session-quit
```

</details>

**Sous KDE Plasma :** déconnectez-vous et reconnectez-vous une fois. C'est tout. Vous n'avez rien à
compiler : à l'étape 2, `install.sh` a déjà compilé la traînée pour votre Plasma et l'a activée,
c'est ce qui a pris une minute.

### 4. Choisir un skin

**Cursor for osu!** s'ouvre de lui-même à la fin de l'installation, puis reste parmi vos
applications. Ajoutez un skin et cliquez dessus. C'est fait !

## Utilisation

- **Ajoutez des skins** avec les boutons **.osk** et **Dossier**, ou faites-les glisser sur la fenêtre.
- **Cliquez sur une carte** pour l'appliquer. **Clic droit** pour la renommer, ouvrir son dossier ou la retirer.
- **Changez la taille** avec le curseur de réglage, ou cliquez sur le nombre et tapez-en un.
- **Paramètres**, en haut, contient le reste : la taille du jeu, garder les curseurs du système,
  surveiller les exports d'osu!lazer et le dossier d'osu!lazer.

### Où trouver des skins ?

- **Depuis osu!lazer :** dans les paramètres de skin du jeu, choisissez le skin et appuyez sur
  **Export**, entre **Rename** et **Delete**. L'application récupère l'export d'elle-même, vous
  n'avez rien d'autre à faire. Les skins fournis avec le jeu ne peuvent pas être exportés.
- **Sur internet :** les joueurs partagent leurs skins en fichiers `.osk`, sur les forums d'osu! et
  sur des sites de skins. Cherchez « osu! skins ». Téléchargez le `.osk` et ajoutez-le avec le bouton **.osk**.

## Dépannage

**La traînée n'apparaît pas.**

- Vous êtes-vous déconnecté puis reconnecté après l'installation ? La traînée ne démarre qu'ensuite.
- **GNOME :** ouvrez l'application **Extensions** et vérifiez que **Cursor for osu! Trail** est
  activée. La traînée demande GNOME 51.
- **KDE Plasma :** ouvrez **Configuration du système → Effets de bureau** et vérifiez que **Cursor
  for osu! Trail** est activé. S'il n'est pas dans la liste, relancez `bash install.sh` dans le
  dossier `cursor-for-osu` et lisez ce qu'il affiche.
- **Dans une session X11**, il n'y a pas de traînée. Choisissez une session Wayland sur l'écran de connexion.

**La traînée disparaît parfois.** C'est voulu : il n'y a pas de traînée au-dessus des fenêtres en
plein écran, pendant qu'une application masque le curseur ni, avec **Garder les curseurs du système**
activé, derrière les curseurs de texte et de redimensionnement.

## Mise à jour

L'application vous prévient quand une nouvelle version sort. Lancez alors :

```sh
cd cursor-for-osu
git pull
bash install.sh
```

Déconnectez-vous et reconnectez-vous si on vous le demande. Sous KDE Plasma, la traînée est
recompilée d'elle-même après les mises à jour de Plasma, à la connexion suivante ; gardez donc les
paquets de l'étape 1. Si vous avez installé sous KDE Plasma avant que la traînée ne passe dans votre
dossier personnel, la première mise à jour demande votre mot de passe une fois, pour retirer
l'ancienne copie du dossier système.

## Désinstallation

```sh
cursor-for-osu uninstall               # ajoutez --keep-data pour garder vos skins et paramètres
```

Votre curseur précédent revient et la traînée est retirée, sous GNOME comme sous KDE Plasma. Les
fichiers de skin que vous avez ajoutés ne sont jamais modifiés. Vous pouvez ensuite supprimer aussi
le dossier `cursor-for-osu`.

## En savoir plus

<details>
<summary>Comment ça marche</summary>

- **Le curseur est un vrai thème de curseurs** généré à partir du skin, c'est donc le curseur
  matériel à faible latence. Sa taille correspond à celle du jeu, Screen Scaling compris.
- **La traînée est dessinée par le bureau** : une extension GNOME Shell (`extension/`) ou un effet
  KWin (`kwin/`). Les durées de fondu, l'espacement et le mélange viennent de `CursorTrail` et
  `LegacyCursorTrail` d'osu!lazer. Elle s'éteint au-dessus des fenêtres en plein écran et pendant
  qu'une application masque le curseur.
- **Garder les curseurs du système** laisse les curseurs de texte, de redimensionnement, de
  déplacement, d'interdiction et la croix à votre thème précédent, teintés aux couleurs du skin.
- **Non pris en charge :** `CursorExpand` (un thème de curseurs ne peut pas réagir aux clics) et les
  skins tournants avec `CursorRotate`, affichés immobiles.

</details>

<details>
<summary>Ligne de commande</summary>

```sh
cursor-for-osu add skin.osk             # ajoute des skins à la liste, --exports ajoute ceux d'osu!lazer
cursor-for-osu list                     # les skins de la liste, * est celui utilisé
cursor-for-osu apply "My skin"          # par nom, une partie suffit, ou un fichier .osk
cursor-for-osu apply "My skin" --size 1.2
cursor-for-osu size 1.2                 # de 0.1 à 2.0, comme dans le jeu
cursor-for-osu trail off                # ou on
cursor-for-osu system-cursors on        # garde les curseurs de texte, de redimensionnement, etc.
cursor-for-osu rename "My skin" "New name"
cursor-for-osu remove "My skin"
cursor-for-osu reset                    # revient au curseur précédent
cursor-for-osu status
```

Tout fonctionne sans ouvrir la fenêtre. Pour changer de skin avec une touche, ajoutez un raccourci
personnalisé dans les paramètres de clavier de votre bureau avec le chemin complet, par exemple
`/home/vous/.local/bin/cursor-for-osu apply "My skin"`.

</details>

<details>
<summary>Langues</summary>

L'application suit la langue de votre bureau : English, Türkçe, Español, Português (Brasil), Deutsch, Français, Русский, Polski, 日本語, 简体中文. Lancez-la dans une autre avec
`LANGUAGE=de cursor-for-osu`. Les traductions sont dans `osu_cursor/locale/`.

</details>

<details>
<summary>Contribuer et tests</summary>

```sh
python3 -m pytest
cmake -S kwin -B build && cmake --build build   # KWin trail and its tests
ctest --test-dir build --output-on-failure
```

Voir [CONTRIBUTING.md](../CONTRIBUTING.md) (en anglais et en turc).

</details>

---

Prise en charge de KDE Plasma par [@MehmetAkifUgur](https://github.com/MehmetAkifUgur).
Un outil fait par des fans, **ni créé par ppy ou osu!, ni affilié à eux**.
[Licence MIT](../LICENSE). Le comportement de la traînée est adapté d'[osu!](https://github.com/ppy/osu)
(MIT, Copyright (c) ppy Pty Ltd), voir [THIRD-PARTY-NOTICES](../THIRD-PARTY-NOTICES).
Les images de skins ne doivent pas être ajoutées à ce dépôt, elles appartiennent à leurs créateurs.
