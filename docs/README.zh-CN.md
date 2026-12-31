<div align="center">

<img src="../data/icons/hicolor/scalable/apps/io.github.egehankara.CursorForOsu.svg" width="112" alt="Cursor for osu! icon">

# Cursor for osu!

**让 osu! 皮肤的光标和拖尾出现在整个 Linux 桌面上。**

GNOME · KDE Plasma · Wayland

[English](../README.md) · [Türkçe](README.tr.md) · [Español](README.es.md) · [Português (Brasil)](README.pt-BR.md) · [Deutsch](README.de.md) · [Français](README.fr.md) · [Русский](README.ru.md) · [Polski](README.pl.md) · [日本語](README.ja.md) · **简体中文**

<img src="../data/screenshots/window-en.png" width="440" alt="显示皮肤列表的 Cursor for osu! 窗口">

</div>

Cursor for osu! 会取出 osu! 皮肤中的光标，把它变成整个 Linux 桌面的鼠标光标：浏览器里、文件管理器里、桌面上都是它。光标后面的**拖尾**也会一起带来，移动鼠标的感觉就和游戏里一样。

把皮肤的 `.osk` 文件或文件夹添加到应用中，**点击它就行了**，不需要解压任何东西。光标大小与 osu!lazer 中相同，拖尾淡出的方式也一样。从 osu!lazer 导出的皮肤会自动出现在应用中，切换皮肤只需点一下。osu! 不必打开，甚至不必安装。想换回原来的光标时，按一个按钮即可。

> [!IMPORTANT]
> **仅支持 Linux。** 需要在 **Wayland** 上使用 **GNOME 51** 或 **KDE Plasma 6.6+**。
> 在较旧的 GNOME 上光标仍然可用，只是没有拖尾。
>
> 不确定自己用的是什么？在终端中运行：
> - `echo $XDG_CURRENT_DESKTOP` 会显示 `GNOME` 或 `KDE`。
> - `echo $XDG_SESSION_TYPE` 会显示 `wayland`。如果显示 `x11`，请在登录界面选择 Wayland 会话。
> - `gnome-shell --version` 或 `plasmashell --version` 会显示版本。

## 安装

<details>
<summary><b>第一次使用终端？</b></summary>

在 GNOME 上打开**终端**或**控制台**，在 KDE Plasma 上打开 **Konsole**。复制命令，用 **Ctrl+Shift+V** 粘贴，然后按**回车**。以 `sudo` 开头的命令会要求输入密码，输入时屏幕上不会显示任何内容，这是正常的。

</details>

### 1. 安装软件包

展开你的发行版，**只运行适合你桌面的那条命令**。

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
<summary><b>在 Fedora、openSUSE 或其他发行版上使用 KDE Plasma</b></summary>

KDE Plasma 上的拖尾已在基于 Arch 的发行版和 Kubuntu 上测试过，在其他发行版上应该也能用：先运行上面适用于你的发行版的 GNOME 命令（在 KDE 上应用同样需要这些软件包），再安装 **cmake**、**extra-cmake-modules**、**C++ 编译器**和 **KWin 开发文件**。如果缺少什么，`install.sh` 会告诉你。即使没有拖尾，光标也能正常使用。

</details>

### 2. 下载并安装应用

```sh
git clone https://github.com/egehankara/cursor-for-osu.git
cd cursor-for-osu
bash install.sh
```

> [!TIP]
> **请保留 `cursor-for-osu` 文件夹。** 更新要从这里进行。

### 3. 开启拖尾

**GNOME：** 注销并重新登录一次即可。

<details>
<summary>在 GNOME 上找不到注销选项？这是对应的终端命令。 <b><i>GNOME KNOWS BEST.</i></b></summary>

```sh
gnome-session-quit
```

</details>

**KDE Plasma：** 注销并重新登录一次即可。你不需要自己编译：第 2 步的 `install.sh` 已经为你的 Plasma 编译并开启了拖尾，那一分钟就是花在这里。

### 4. 选择皮肤

安装完成后，**Cursor for osu!** 会自动打开，之后也可以在应用列表中找到它。添加一个皮肤并点击它，就完成了！

## 使用方法

- **添加皮肤**：使用 **.osk** 和**文件夹**按钮，或把皮肤拖到窗口上。
- **点击卡片**即可应用。**右键点击**可以重命名、打开文件夹或移除。
- **调整大小**：拖动滑块，或点击数字直接输入。
- 其余选项都在顶部的**设置**中：游戏内大小、保留系统光标、监视 osu!lazer 导出，以及 osu!lazer 文件夹。

### 从哪里获取皮肤？

- **从 osu!lazer：** 在游戏的皮肤设置中选择皮肤，然后点击 **Rename** 和 **Delete** 之间的 **Export**。应用会自动获取导出的皮肤，不需要其他操作。游戏自带的皮肤无法导出。
- **从网上：** 玩家们会在 osu! 论坛和皮肤网站上以 `.osk` 文件的形式分享皮肤。搜索“osu! skins”，下载 `.osk`，再用 **.osk** 按钮添加。

## 疑难解答

**拖尾没有出现。**

- 安装后有没有注销并重新登录？拖尾在那之后才会开始工作。
- **GNOME：** 打开**扩展**应用，确认 **Cursor for osu! Trail** 已开启。拖尾需要 GNOME 51。
- **KDE Plasma：** 打开**系统设置 → 桌面特效**，确认 **Cursor for osu! Trail** 已开启。如果列表中没有它，请在 `cursor-for-osu` 文件夹中再次运行 `bash install.sh`，并阅读它显示的内容。
- **X11 会话**中没有拖尾。请在登录界面选择 Wayland 会话。

**拖尾有时会消失。** 这是有意为之：在全屏窗口上方、应用隐藏光标时，以及开启**保留系统光标**后显示文本光标和调整大小光标时，都没有拖尾。

## 更新

有新版本时应用会通知你。届时运行：

```sh
cd cursor-for-osu
git pull
bash install.sh
```

如果提示你注销，请注销并重新登录。在 KDE Plasma 上，Plasma 更新后，拖尾会在下次登录时自动重新编译，所以请保留第 1 步安装的软件包。如果你在拖尾移到主文件夹之前就已在 KDE Plasma 上安装，第一次更新会要求输入一次密码，用来删除系统文件夹中的旧副本。

## 卸载

```sh
cursor-for-osu uninstall               # 加上 --keep-data 可保留皮肤和设置
```

无论在 GNOME 还是 KDE Plasma 上，之前的光标都会恢复，拖尾也会被移除。你添加皮肤时所用的原始文件绝不会被改动。之后也可以删除 `cursor-for-osu` 文件夹。

## 更多

<details>
<summary>工作原理</summary>

- **光标是真正的光标主题**，由皮肤生成，因此是低延迟的硬件光标。它的大小与游戏一致，包括 Screen Scaling。
- **拖尾由桌面绘制**：GNOME Shell 扩展（`extension/`）或 KWin 特效（`kwin/`）。淡出时间、间距和混合方式来自 osu!lazer 的 `CursorTrail` 和 `LegacyCursorTrail`。在全屏窗口上方以及应用隐藏光标时会关闭。
- **保留系统光标**会让文本、调整大小、移动、禁止和十字光标继续使用之前的主题，并染上皮肤的颜色。
- **不支持：** `CursorExpand`（光标主题无法响应点击）和带 `CursorRotate` 的旋转皮肤（会静止显示）。

</details>

<details>
<summary>命令行</summary>

```sh
cursor-for-osu add skin.osk             # 将皮肤添加到列表，--exports 添加 osu!lazer 导出的皮肤
cursor-for-osu list                     # 列表中的皮肤，* 表示正在使用
cursor-for-osu apply "My skin"          # 按名称（部分名称即可）或 .osk 文件
cursor-for-osu apply "My skin" --size 1.2
cursor-for-osu size 1.2                 # 0.1 到 2.0，与游戏相同
cursor-for-osu trail off                # 或 on
cursor-for-osu system-cursors on        # 保留文本、调整大小等光标
cursor-for-osu rename "My skin" "New name"
cursor-for-osu remove "My skin"
cursor-for-osu reset                    # 恢复之前的光标
cursor-for-osu status
```

所有操作都不需要打开窗口。要用按键切换皮肤，请在桌面的键盘设置中添加自定义快捷键并填写完整路径，例如 `/home/user/.local/bin/cursor-for-osu apply "My skin"`。

</details>

<details>
<summary>语言</summary>

应用会跟随桌面语言：English, Türkçe, Español, Português (Brasil), Deutsch, Français, Русский, Polski, 日本語, 简体中文。要用其他语言启动，请运行 `LANGUAGE=de cursor-for-osu`。翻译位于 `osu_cursor/locale/`。

</details>

<details>
<summary>参与贡献与测试</summary>

```sh
python3 -m pytest
cmake -S kwin -B build && cmake --build build   # KWin trail and its tests
ctest --test-dir build --output-on-failure
```

请参阅 [CONTRIBUTING.md](../CONTRIBUTING.md)（英语和土耳其语）。

</details>

---

KDE Plasma 支持由 [@MehmetAkifUgur](https://github.com/MehmetAkifUgur) 贡献。
这是爱好者制作的工具，**并非由 ppy 或 osu! 制作，也与其没有关联**。
[MIT 许可证](../LICENSE)。拖尾行为改编自 [osu!](https://github.com/ppy/osu)（MIT, Copyright (c) ppy Pty Ltd），请参阅 [THIRD-PARTY-NOTICES](../THIRD-PARTY-NOTICES)。
皮肤图片属于其创作者，请勿添加到本仓库。
