<div align="center">

<img src="../data/icons/hicolor/scalable/apps/io.github.egehankara.CursorForOsu.svg" width="112" alt="Cursor for osu! icon">

# Cursor for osu!

**O cursor e o rastro da sua skin do osu!, em toda a sua área de trabalho Linux.**

GNOME · KDE Plasma · Wayland

[English](../README.md) · [Türkçe](README.tr.md) · [Español](README.es.md) · **Português (Brasil)** · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [Polski](README.pl.md) · [日本語](README.ja.md) · [简体中文](README.zh-CN.md)

<img src="../data/screenshots/window-en.png" width="440" alt="A janela do Cursor for osu! com uma lista de skins">

</div>

O Cursor for osu! pega o cursor de uma skin do osu! e faz dele o cursor do seu mouse em toda a sua
área de trabalho Linux: no navegador, no gerenciador de arquivos e na própria área de trabalho. O
**rastro** atrás dele vem junto, então mover o mouse dá a mesma sensação que no jogo.

Adicione o arquivo `.osk` ou a pasta de uma skin ao aplicativo e **clique nela, é só isso**. Não
precisa descompactar nada. O cursor tem o mesmo tamanho que no osu!lazer e o rastro some do mesmo
jeito. As skins que você exporta do osu!lazer aparecem sozinhas no aplicativo, então trocar entre
elas é um clique. O osu! não precisa estar aberto, nem mesmo instalado. Quando quiser seu cursor
antigo de volta, basta um botão.

> [!IMPORTANT]
> **Somente Linux.** Você precisa do **GNOME 51** ou do **KDE Plasma 6.6+**, no **Wayland**.
> Em um GNOME mais antigo o cursor ainda funciona, só o rastro que não.
>
> Não sabe o que você tem? Execute isto em um terminal:
> - `echo $XDG_CURRENT_DESKTOP` mostra `GNOME` ou `KDE`.
> - `echo $XDG_SESSION_TYPE` mostra `wayland`. Se aparecer `x11`, escolha uma sessão Wayland na tela de login.
> - `gnome-shell --version` ou `plasmashell --version` mostra a sua versão.

## Instalação

<details>
<summary><b>Nunca usou o terminal?</b></summary>

Abra o **Terminal** ou **Console** no GNOME, ou o **Konsole** no KDE Plasma. Copie um comando, cole
com **Ctrl+Shift+V** e aperte **Enter**. Comandos que começam com `sudo` pedem a sua senha, e nada
aparece enquanto você digita. Isso é normal.

</details>

### 1. Instale os pacotes

Abra a sua distribuição e execute **somente o comando do seu ambiente**.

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
<summary><b>KDE Plasma no Fedora, openSUSE ou outra distribuição</b></summary>

O rastro no KDE Plasma foi testado em distribuições baseadas no Arch e no Kubuntu. Em outras também
deve funcionar: instale o comando do GNOME da sua distribuição acima (o aplicativo também precisa
desses pacotes no KDE), mais o **cmake**, o **extra-cmake-modules**, um **compilador C++** e os
**arquivos de desenvolvimento do KWin**. Se faltar algo, o `install.sh` avisa, e o cursor funciona
mesmo sem o rastro.

</details>

### 2. Baixe e instale o aplicativo

```sh
git clone https://github.com/egehankara/cursor-for-osu.git
cd cursor-for-osu
bash install.sh
```

> [!TIP]
> **Guarde a pasta `cursor-for-osu`.** As atualizações são feitas a partir dela.

### 3. Ative o rastro

**No GNOME:** encerre a sessão e entre de novo uma vez. É só isso.

<details>
<summary>Não acha a opção de encerrar a sessão no GNOME? Aqui está o comando do terminal. <b><i>GNOME KNOWS BEST.</i></b></summary>

```sh
gnome-session-quit
```

</details>

**No KDE Plasma:** encerre a sessão e entre de novo uma vez. É só isso. Você não precisa compilar
nada: o `install.sh`, no passo 2, já compilou o rastro para o seu Plasma e o ativou, foi para isso
aquele minuto.

### 4. Escolha uma skin

O **Cursor for osu!** abre sozinho quando a instalação termina e depois fica entre os seus
aplicativos. Adicione uma skin e clique nela. Pronto!

## Como usar

- **Adicione skins** com os botões **.osk** e **Pasta**, ou arraste-as para a janela.
- **Clique em um cartão** para aplicar. **Clique com o botão direito** para renomear, abrir a pasta ou remover.
- **Mude o tamanho** com o controle deslizante, ou clique no número e digite um.
- **Configurações**, no topo, tem o resto: o tamanho do jogo, manter os cursores do sistema,
  acompanhar as exportações do osu!lazer e a pasta do osu!lazer.

### Onde consigo skins?

- **Do osu!lazer:** nas configurações de skin do jogo, escolha a skin e aperte **Export**, entre
  **Rename** e **Delete**. O aplicativo pega a exportação sozinho, você não precisa fazer mais nada.
  As skins do próprio jogo não podem ser exportadas.
- **Da internet:** os jogadores compartilham skins como arquivos `.osk`, nos fóruns do osu! e em
  sites de skins. Pesquise por "osu! skins". Baixe o `.osk` e adicione com o botão **.osk**.

## Solução de problemas

**O rastro não aparece.**

- Você encerrou a sessão e entrou de novo depois de instalar? O rastro só começa depois disso.
- **GNOME:** abra o aplicativo **Extensões** e veja se **Cursor for osu! Trail** está ativada. O
  rastro precisa do GNOME 51.
- **KDE Plasma:** abra **Configurações do Sistema → Efeitos da área de trabalho** e veja se
  **Cursor for osu! Trail** está ativado. Se não estiver na lista, execute `bash install.sh` de novo
  na pasta `cursor-for-osu` e leia o que ele diz.
- **Em uma sessão X11** não há rastro. Escolha uma sessão Wayland na tela de login.

**O rastro some às vezes.** É de propósito: não há rastro sobre janelas em tela cheia, enquanto um
aplicativo esconde o cursor e, com **Manter os cursores do sistema** ativado, atrás dos cursores de
texto e de redimensionar.

## Atualização

O aplicativo avisa quando sai uma versão nova. Então execute:

```sh
cd cursor-for-osu
git pull
bash install.sh
```

Encerre a sessão e entre de novo se ele pedir. No KDE Plasma o rastro é recompilado sozinho depois
das atualizações do Plasma, no login seguinte, então mantenha instalados os pacotes do passo 1. Se
você instalou no KDE Plasma antes de o rastro ir para a sua pasta pessoal, a primeira atualização
pede a sua senha uma vez, para remover a cópia antiga da pasta do sistema.

## Desinstalação

```sh
cursor-for-osu uninstall               # adicione --keep-data para manter suas skins e configurações
```

Seu cursor anterior volta e o rastro é removido, tanto no GNOME quanto no KDE Plasma. Os arquivos de
skin que você adicionou nunca são alterados. Depois disso você também pode apagar a pasta
`cursor-for-osu`.

## Mais

<details>
<summary>Como funciona</summary>

- **O cursor é um tema de cursor de verdade** gerado a partir da skin, ou seja, é o cursor de
  hardware de baixa latência. O tamanho é igual ao do jogo, incluindo o Screen Scaling.
- **O rastro é desenhado pelo ambiente**: uma extensão do GNOME Shell (`extension/`) ou um efeito do
  KWin (`kwin/`). Os tempos de desvanecimento, o espaçamento e a mistura vêm do `CursorTrail` e do
  `LegacyCursorTrail` do osu!lazer. Ele desliga sobre janelas em tela cheia e enquanto um aplicativo
  esconde o cursor.
- **Manter os cursores do sistema** deixa os cursores de texto, redimensionar, mover, não permitido e
  mira com o seu tema anterior, tingidos com as cores da skin.
- **Sem suporte:** `CursorExpand` (um tema de cursor não reage a cliques) e skins com `CursorRotate`
  giratório, que aparecem paradas.

</details>

<details>
<summary>Linha de comando</summary>

```sh
cursor-for-osu add skin.osk             # adiciona skins à lista, --exports adiciona as do osu!lazer
cursor-for-osu list                     # as skins da lista, * é a que está em uso
cursor-for-osu apply "My skin"          # pelo nome, uma parte basta, ou um arquivo .osk
cursor-for-osu apply "My skin" --size 1.2
cursor-for-osu size 1.2                 # de 0.1 a 2.0, como no jogo
cursor-for-osu trail off                # ou on
cursor-for-osu system-cursors on        # mantém os cursores de texto, redimensionar e similares
cursor-for-osu rename "My skin" "New name"
cursor-for-osu remove "My skin"
cursor-for-osu reset                    # volta ao cursor anterior
cursor-for-osu status
```

Tudo funciona sem abrir a janela. Para trocar de skin com uma tecla, adicione um atalho
personalizado nas configurações de teclado do seu ambiente com o caminho completo, como
`/home/usuario/.local/bin/cursor-for-osu apply "My skin"`.

</details>

<details>
<summary>Idiomas</summary>

O aplicativo segue o idioma do seu ambiente: English, Türkçe, Español, Português (Brasil), Deutsch, Français, Русский, Polski, 日本語, 简体中文. Abra em outro com
`LANGUAGE=de cursor-for-osu`. As traduções ficam em `osu_cursor/locale/`.

</details>

<details>
<summary>Contribuir e testes</summary>

```sh
python3 -m pytest
cmake -S kwin -B build && cmake --build build   # KWin trail and its tests
ctest --test-dir build --output-on-failure
```

Veja [CONTRIBUTING.md](../CONTRIBUTING.md) (em inglês e turco).

</details>

---

Suporte ao KDE Plasma por [@MehmetAkifUgur](https://github.com/MehmetAkifUgur).
Uma ferramenta feita por fãs, **não criada pela ppy ou pelo osu! nem afiliada a eles**.
[Licença MIT](../LICENSE). O comportamento do rastro é adaptado do [osu!](https://github.com/ppy/osu)
(MIT, Copyright (c) ppy Pty Ltd), veja [THIRD-PARTY-NOTICES](../THIRD-PARTY-NOTICES).
Imagens de skins não devem ser adicionadas a este repositório, elas pertencem aos seus criadores.
