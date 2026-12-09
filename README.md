<div align="center">

<img src="runtime/totk.png" width="128" alt="SteelTemple SkywardTears icon">

# ✦ SteelTemple SkywardTears

### The Legend of Zelda: Tears of the Kingdom — Switch 2 Edition, running natively on Windows PC

*A native static recompilation of the Nintendo Switch 2 Edition (`v1.4.3`), not an emulator.*

[![Platform](https://img.shields.io/badge/platform-Windows%2010%20%7C%2011-0078D6?style=for-the-badge&logo=windows&logoColor=white)](#-requirements)
[![Vulkan](https://img.shields.io/badge/Vulkan-1.3-AC162C?style=for-the-badge&logo=vulkan&logoColor=white)](#-under-the-hood)
[![Edition](https://img.shields.io/badge/Switch%202%20Edition-v1.4.3-38D9FF?style=for-the-badge&labelColor=0B1324)](#-quick-start)
[![Release](https://img.shields.io/badge/release-0.1.0%20Early%20Release-F4CC60?style=for-the-badge&labelColor=0B1324)](https://github.com/STS78721/SkywardTears/releases/tag/0.1.0)
[![License](https://img.shields.io/badge/license-GPL--3.0%2B-blue?style=for-the-badge)](#-credits--licence)

**[Quick start](#-quick-start)** · **[Features](#-highlights)** · **[Status](#-status)** · **[How it works](#-under-the-hood)** · **[Changelog](CHANGELOG.md)** · **[Credits](#-credits--licence)**

</div>

---

> [!WARNING]
> **Early Release (`0.1.0`):** *The Legend of Zelda: Tears of the Kingdom — Switch 2 Edition* is playable natively on Windows PC right now, but as an initial `0.1.0` release you may still encounter occasional rendering quirks, first-time shader translation stutters, or GPU/driver edge cases across different hardware setups. Updates will continue to refine visuals, performance, and stability.

> [!IMPORTANT]
> **No game files are included.** You need your own legally dumped copy of **The Legend of Zelda: Tears of the Kingdom — Nintendo Switch 2 Edition (`v1.4.3`, Title ID `0400F2C0115B6001`)** as either a `.nup` container or extracted `ExeFS` and `RomFS` folders. This repository contains only the recompiler, native runtime, launcher, and setup wizard.

> [!NOTE]
> **Clean Zero-Config Defaults:** SteelTemple SkywardTears ships with zero developer `.ini` files or personal playtest settings. First launch starts safely at `1920x1080` Windowed, Switch 2 Original (`1440p`) output canvas, AMD FSR 1.0 (`Quality`), `DLSS AI Model = auto`, Stock Shadows (`1x`), Frame Generation Off, `60 FPS` pacing, and automatic Windows language detection across all 15 supported languages. Adjust resolution up to native `4K (2160p)`, NVIDIA DLSS 4 / 4.5, Intel XeSS, Frame Generation, shadows, and controls anytime inside **SkywardLauncher** or the in-game `F1` menu.

## ✨ Highlights

<table>
<tr>
<td width="50%" valign="top">

### 🚀 Native Windows PC binary (`totk.exe`)
All **279,400** ARM64 functions across `main`, `subsdk0`, and `sdk` are statically lifted ahead of time into C and compiled natively on your PC with bundled LLVM Clang and Ninja. No CPU interpreter or dynamic JIT runs while playing.

### 🖼️ True 4K Canvas + AAA Super Resolution
Choose **Original (`1440p`)**, **`1080p`**, **`1440p`**, or **native `4K (2160p)`** canvas and HUD, paired with live 3D internal resolution presets (**Native / DLAA 100%**, **Quality 67%**, **Balanced 58%**, **Performance 50%**, **Ultra Performance 33%**):
- **NVIDIA DLSS Super Resolution** (DLSS 4 Preset K & DLSS 4.5 Preset M/L with automatic per-tier selection or manual model override, full-canvas rendering, and automatic mip-bias tuning).
- **AMD FidelityFX FSR 1.0** with RCAS sharpening (automatically disabled when DLSS or XeSS is active).
- **Intel XeSS** runtime upscaling on supported GPUs.

### ⚡ Frame Generation, Reflex & Smart Shadows
- Optional **NVIDIA DLSS Frame Generation (`2x`–`4x`, up to `6x` on RTX 50 series)** and **GPU optical-flow Frame Generation** with live overlay readout (`FG 2x/3x/4x/6x`).
- **NVIDIA Reflex** / **AMD Anti-Lag 2** low-latency pacing.
- **Smart Shadow Scaling (`1x`–`4x`)** boosting close and mid-cascade shadow sharpness while capping distant world-shadow atlases to preserve frame pacing and VRAM.

</td>
<td width="50%" valign="top">

### ✦ Celestial Switch 2 F1 Menu & Visual Identity
Press **F1** or **Esc** (or **Back + Y** on a controller) for the **SkywardTears Switch 2 Edition** overlay in a custom deep sapphire, sky-azure, and sacred-gold theme (plus Dark and Light themes), live frametime/FG telemetry, analog stick sensitivity sliders, cheats, Amiibo manager, and instant config saving to `totk.ini`.

### 🖥️ Standalone Setup Wizard & SkywardLauncher
Install cleanly with **`SteelTemple-SkywardTears-0.1.0-Full-Setup-Wizard.exe`** (no admin rights required) or the portable zip: bundled Python 3.14, LLVM-MinGW, Ninja, and `ns2_xlate` verify all 5 Switch 2 `v1.4.3` ExeFS SHA-256 hashes from your `.nup` container or dump folders and build `totk.exe` locally in one click — no external developer tools needed.

### 🕹️ All 15 Languages, Controllers, Mods & Saves
- Automatic Windows locale matching across all **15** Switch 2 Edition languages (`en-US`, `en-GB`, `ja`, `fr`, `fr-CA`, `de`, `it`, `es`, `es-419`, `nl`, `pt-BR`, `ru`, `ko`, `zh-Hans`, `zh-Hant`), with clean `en-US` fallback for unsupported system locales.
- Full support for Switch / Switch 2 Pro, DualSense, Xbox controllers (with selectable button prompts & customizable analog stick sensitivity), motion/gyro, keyboard & mouse, local mod loading, and timestamped save backups.

</td>
</tr>
</table>

## 📊 Status (`0.1.0` Early Release)

| Area | State |
|---|---|
| Boot, opening sequence, menus & title screen | ✅ Working |
| Sky Islands, Surface & Depths 3D gameplay (60 FPS target) | ✅ Playable |
| Grass cutting, fire ignition & world terrain physics | ✅ Working |
| Native `1080p` / `1440p` / `2160p (4K)` canvas & HUD | ✅ Working |
| NVIDIA DLSS 4 / 4.5, AMD FSR 1.0, Intel XeSS & Frame Generation | ✅ Working |
| Smart Shadows (`1x`–`4x`), Reflex & analog stick tuning | ✅ Working |
| Audio, saves, Amiibo, mods & all 15 languages | ✅ Working |
| First-time shader traversal stutters & GPU driver edge cases | ⚠️ Early release — improves as local shader cache warms |
| Online services | ❌ Not supported, by design |

## 🚀 Quick start

**1. Install SteelTemple SkywardTears**

Download **`0.1.0`** from the **[Releases page](https://github.com/STS78721/SkywardTears/releases/tag/0.1.0)**:
- Run **`SteelTemple-SkywardTears-0.1.0-Full-Setup-Wizard.exe`** (no administrator rights required), or extract **`SteelTemple-SkywardTears-0.1.0-Portable-StandAlone.zip`**.

**2. Set up from your Switch 2 Edition `v1.4.3` dump**

Open **SkywardLauncher** → **SETUP FROM DUMP**, then choose one of:
- a **`.nup`** container (combined, or split base + `1.4.3` update in the same folder),
- an extracted dump folder (`ExeFS` + `RomFS`, or NUP `updates\<ver>` tree), or
- your **`ExeFS`** and **`RomFS`** folders directly.

Click **VERIFY & BUILD TOTK.EXE**. Setup verifies all 5 Switch 2 `v1.4.3` ExeFS SHA-256 hashes (`main`, `main.npdm`, `rtld`, `sdk`, `subsdk0`), packs RomFS, lifts all 3 ARM64 modules (`main`, `subsdk0`, `sdk`) to C, compiles and links `totk.exe` natively, and warms initial shaders.

**3. Play:** click **PLAY SKYWARDTEARS** (or launch `totk.exe` directly).

<details>
<summary>Building from source (developers)</summary>

```bat
python tools\check_content.py
python recomp\gen.py --exefs "<dump>\exefs" --out generated\totkns2 --patches recomp\patches-totkns2.txt --modules main,subsdk0,sdk
python tools\pack_romfs.py --dir "<dump>\romfs" --out romfs_packed
python tools\build_game.py --version totkns2 --expected tools\data\expected-totkns2.json --gen generated\totkns2 --exefs "<dump>\exefs" --romfs romfs_packed
python tools\build_skyward_release.py
```

</details>

## 🖥️ Requirements

| | Minimum | Recommended |
|---|---|---|
| OS | Windows 10 64-bit | Windows 11 64-bit |
| CPU | x86-64 with AVX2 (x86-64-v3) | 8+ cores |
| GPU | Vulkan 1.3, 8 GB VRAM | NVIDIA RTX 30/40/50 or AMD RX 6000/7000/9000, 12+ GB VRAM |
| RAM | 16 GB | 32 GB |
| Disk | ~35 GB free during setup | NVMe SSD |

## ⚙️ Settings

Press **F1** or **Esc** in-game, or configure before launch inside **SkywardLauncher → GRAPHICS & INPUT**. Settings save cleanly to `totk.ini` next to `totk.exe` (see [`totk.ini.example`](totk.ini.example) for every option), and any setting can also be overridden with `TOTK_` or `NS2_` environment variables.

## 🔧 Under the hood

```mermaid
flowchart LR
    A["Your Switch 2 v1.4.3 dump<br/>.nup or ExeFS + RomFS"] --> B["recomp/<br/>ARM64 → C lifter"]
    B --> C["Generated C<br/>279,400 functions (3 modules)"]
    C --> D["Bundled LLVM Clang + Ninja<br/>on your PC"]
    E["runtime/<br/>NVN 2 on Vulkan 1.3,<br/>DLSS / FSR / XeSS / FG,<br/>Horizon OS & Celestial F1 UI"] --> F["totk.exe ✦"]
    D --> F
    A --> G["pack_romfs.py<br/>RomFS image + index"] --> F
```

- **CPU:** *Tears of the Kingdom — Switch 2 Edition*'s three static ARM64 modules (`main`, `subsdk0`, `sdk`) are lifted ahead of time to C ([`recomp/`](recomp/)); [`runtime/`](runtime/) provides the Horizon OS kernel, virtual memory layout, symbol resolution, audio, controller/gyro input, mod loader, and Celestial F1 settings overlay.
- **GPU:** Switch 2 NVN 2 commands and Ampere (`SM86`) shaders translate onto **Vulkan 1.3** with Graphics Pipeline Libraries, GPU compute mirror write-back, ASTC compute decoding, NVIDIA DLSS Super Resolution & Frame Generation, AMD FSR 1.0, Intel XeSS, and per-tier smart shadow scaling.
- **Release Versioning:** [`VERSION`](VERSION) and [`launcher/skyward_version.txt`](launcher/skyward_version.txt) keep version metadata aligned across the Setup Wizard, `SkywardLauncher.exe`, Windows Installed Apps, `totk.exe`, and [`CHANGELOG.md`](CHANGELOG.md).

## 🙏 Credits & licence

Built with **Universal NS2 to PC**, **Eglantine** (Ampere SM86 shader lowering), **Ryujinx**, **SDL3**, **Dear ImGui**, **Vulkan Memory Allocator (VMA)**, **libopus**, **libvpx**, **dav1d**, **zstd**, **FidelityFX FSR**, **NVIDIA Streamline / DLSS**, and **Intel XeSS**.

Licensed under the **GNU GPL v3 or later** (see [`LICENSE`](LICENSE)); permissive and third-party notices are preserved in [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).

---

<div align="center">

<sub>The Legend of Zelda: Tears of the Kingdom and Nintendo Switch 2 are trademarks of Nintendo. This is an unofficial non-commercial fan research project, not affiliated with or endorsed by Nintendo. Please support the official release.</sub>

</div>
