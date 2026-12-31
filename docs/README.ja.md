<div align="center">

<img src="../data/icons/hicolor/scalable/apps/io.github.egehankara.CursorForOsu.svg" width="112" alt="Cursor for osu! icon">

# Cursor for osu!

**osu! スキンのカーソルとトレイルを、Linux デスクトップ全体で。**

GNOME · KDE Plasma · Wayland

[English](../README.md) · [Türkçe](README.tr.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [Polski](README.pl.md) · **日本語** · [简体中文](README.zh-CN.md)

<img src="../data/screenshots/window-en.png" width="440" alt="スキンの一覧を表示した Cursor for osu! のウィンドウ">

</div>

Cursor for osu! は、osu! スキンのカーソルを Linux デスクトップ全体のマウスカーソルにします。ブラウザーでも、ファイルマネージャーでも、デスクトップの上でも使えます。後ろに続く**トレイル**も一緒なので、マウスの動きがゲームと同じ感覚になります。

スキンの `.osk` ファイルかフォルダーをアプリに追加して、**クリックするだけ**です。展開する必要はありません。カーソルの大きさは osu!lazer と同じで、トレイルの消え方も同じです。osu!lazer からエクスポートしたスキンは自動でアプリに表示されるので、切り替えはワンクリックです。osu! を起動しておく必要はなく、インストールされていなくてもかまいません。元のカーソルには、ボタンひとつで戻せます。

> [!IMPORTANT]
> **Linux 専用です。** **Wayland** 上の **GNOME 51** または **KDE Plasma 6.6 以降**が必要です。
> それより古い GNOME でもカーソルは使えますが、トレイルは表示されません。
>
> 自分の環境がわからないときは、端末で次を実行してください。
> - `echo $XDG_CURRENT_DESKTOP` は `GNOME` または `KDE` と表示します。
> - `echo $XDG_SESSION_TYPE` は `wayland` と表示します。`x11` と出たら、ログイン画面で Wayland セッションを選んでください。
> - `gnome-shell --version` または `plasmashell --version` はバージョンを表示します。

## インストール

<details>
<summary><b>端末を使うのは初めてですか？</b></summary>

GNOME では**端末**または**コンソール**、KDE Plasma では **Konsole** を開きます。コマンドをコピーし、**Ctrl+Shift+V** で貼り付けて **Enter** を押します。`sudo` で始まるコマンドはパスワードを尋ねます。入力中は何も表示されませんが、それが正常です。

</details>

### 1. パッケージをインストールする

お使いのディストリビューションを開き、**自分のデスクトップ用のコマンドだけ**を実行してください。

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
<summary><b>Fedora、openSUSE、その他のディストリビューションの KDE Plasma</b></summary>

KDE Plasma のトレイルは、Arch 系ディストリビューションと Kubuntu でテストしています。ほかの環境でも動くはずです。上にある自分のディストリビューションの GNOME 用コマンドを実行し（KDE でもアプリに必要です）、さらに **cmake**、**extra-cmake-modules**、**C++ コンパイラー**、**KWin の開発ファイル**をインストールしてください。足りないものがあれば `install.sh` が知らせます。トレイルがなくてもカーソルは使えます。

</details>

### 2. アプリをダウンロードしてインストールする

```sh
git clone https://github.com/egehankara/cursor-for-osu.git
cd cursor-for-osu
bash install.sh
```

> [!TIP]
> **`cursor-for-osu` フォルダーは残しておいてください。** 更新はこのフォルダーから行います。

### 3. トレイルをオンにする

**GNOME:** 一度ログアウトして、ログインし直します。それだけです。

<details>
<summary>GNOME でログアウトが見つかりませんか？ 端末のコマンドはこちらです。 <b><i>GNOME KNOWS BEST.</i></b></summary>

```sh
gnome-session-quit
```

</details>

**KDE Plasma:** 一度ログアウトして、ログインし直します。それだけです。自分でビルドする必要はありません。手順 2 の `install.sh` が、お使いの Plasma 用にトレイルをビルドしてオンにしています。1 分ほどかかったのはそのためです。

### 4. スキンを選ぶ

インストールが終わると **Cursor for osu!** が自動で開きます。次からはアプリ一覧から開けます。スキンを追加してクリックすれば完了です。

## 使い方

- **スキンを追加**するには、**.osk** ボタンか**フォルダー**ボタンを使うか、ウィンドウにドラッグします。
- **カードをクリック**すると適用されます。**右クリック**で名前の変更、フォルダーを開く、削除ができます。
- **サイズを変える**には、スライダーを動かすか、数字をクリックして入力します。
- 上部の**設定**には、ゲーム内のサイズ、システムカーソルを残す設定、osu!lazer のエクスポートの監視、osu!lazer のフォルダーがあります。

### スキンはどこで手に入りますか？

- **osu!lazer から:** ゲームのスキン設定でスキンを選び、**Rename** と **Delete** の間にある **Export** を押します。エクスポートはアプリが自動で取り込むので、ほかの操作は不要です。ゲームに付属のスキンはエクスポートできません。
- **インターネットから:** プレイヤーは osu! のフォーラムやスキンのサイトで、スキンを `.osk` ファイルとして公開しています。「osu! skins」で検索し、`.osk` をダウンロードして **.osk** ボタンで追加してください。

## 困ったときは

**トレイルが表示されない。**

- インストール後にログアウトしてログインし直しましたか？ トレイルはその後に動き始めます。
- **GNOME:** **拡張機能**アプリを開き、**Cursor for osu! Trail** がオンになっているか確認してください。トレイルには GNOME 51 が必要です。
- **KDE Plasma:** **システム設定 → デスクトップ効果**を開き、**Cursor for osu! Trail** がオンになっているか確認してください。一覧にない場合は、`cursor-for-osu` フォルダーで `bash install.sh` をもう一度実行し、表示される内容を読んでください。
- **X11 セッション**ではトレイルは表示されません。ログイン画面で Wayland セッションを選んでください。

**トレイルがときどき消える。** これは仕様です。全画面ウィンドウの上、アプリがカーソルを隠している間、そして**システムカーソルを残す**がオンのときのテキストカーソルとサイズ変更カーソルでは、トレイルは表示されません。

## 更新

新しいバージョンが出るとアプリが知らせます。そのときは次を実行してください。

```sh
cd cursor-for-osu
git pull
bash install.sh
```

指示が出たら、ログアウトしてログインし直してください。KDE Plasma では、Plasma の更新後、次のログイン時にトレイルが自動でビルドし直されます。手順 1 のパッケージは残しておいてください。トレイルがホームフォルダーに移る前に KDE Plasma にインストールした場合は、システムフォルダーの古いコピーを削除するため、最初の更新で一度だけパスワードを尋ねます。

## アンインストール

```sh
cursor-for-osu uninstall               # --keep-data を付けるとスキンと設定が残ります
```

GNOME でも KDE Plasma でも、以前のカーソルに戻り、トレイルは削除されます。追加元のスキンファイルには一切触れません。その後、`cursor-for-osu` フォルダーも削除してかまいません。

## 詳細

<details>
<summary>仕組み</summary>

- **カーソルは本物のカーソルテーマ**で、スキンから作られます。そのため低遅延のハードウェアカーソルになります。大きさは Screen Scaling も含めてゲームと一致します。
- **トレイルはデスクトップが描画します。** GNOME Shell 拡張機能（`extension/`）または KWin エフェクト（`kwin/`）です。消えるまでの時間、間隔、合成方法は osu!lazer の `CursorTrail` と `LegacyCursorTrail` に基づいています。全画面ウィンドウの上や、アプリがカーソルを隠している間はオフになります。
- **システムカーソルを残す**をオンにすると、テキスト、サイズ変更、移動、禁止、十字のカーソルは以前のテーマのまま、スキンの色に染まります。
- **非対応:** `CursorExpand`（カーソルテーマはクリックに反応できません）と、`CursorRotate` で回転するスキン（静止した状態で表示されます）。

</details>

<details>
<summary>コマンドライン</summary>

```sh
cursor-for-osu add skin.osk             # リストにスキンを追加、--exports は osu!lazer のものを追加
cursor-for-osu list                     # リストのスキン、* は使用中
cursor-for-osu apply "My skin"          # 名前（一部でも可）または .osk ファイル
cursor-for-osu apply "My skin" --size 1.2
cursor-for-osu size 1.2                 # ゲームと同じ 0.1 から 2.0
cursor-for-osu trail off                # または on
cursor-for-osu system-cursors on        # テキストやサイズ変更などのカーソルを残す
cursor-for-osu rename "My skin" "New name"
cursor-for-osu remove "My skin"
cursor-for-osu reset                    # 以前のカーソルに戻す
cursor-for-osu status
```

どれもウィンドウを開かずに使えます。キーでスキンを切り替えるには、デスクトップのキーボード設定でカスタムショートカットを追加し、`/home/user/.local/bin/cursor-for-osu apply "My skin"` のように完全なパスを指定してください。

</details>

<details>
<summary>言語</summary>

アプリはデスクトップの言語に従います: English, Türkçe, Español, Português (Brasil), Deutsch, Français, Русский, Polski, 日本語, 简体中文。別の言語で起動するには `LANGUAGE=de cursor-for-osu` を使います。翻訳は `osu_cursor/locale/` にあります。

</details>

<details>
<summary>開発への参加とテスト</summary>

```sh
python3 -m pytest
cmake -S kwin -B build && cmake --build build   # KWin trail and its tests
ctest --test-dir build --output-on-failure
```

[CONTRIBUTING.md](../CONTRIBUTING.md)（英語とトルコ語）をご覧ください。

</details>

---

KDE Plasma 対応: [@MehmetAkifUgur](https://github.com/MehmetAkifUgur)。
ファンが作ったツールで、**ppy や osu! が作ったものではなく、提携もしていません**。
[MIT ライセンス](../LICENSE)。トレイルの動作は [osu!](https://github.com/ppy/osu)（MIT, Copyright (c) ppy Pty Ltd）をもとにしています。[THIRD-PARTY-NOTICES](../THIRD-PARTY-NOTICES) をご覧ください。
スキンの画像は作者のものなので、このリポジトリに追加しないでください。
