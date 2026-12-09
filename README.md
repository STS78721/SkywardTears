<div align="center">

<img src="runtime/totk.png" width="128" alt="SteelTemple SkywardTears icon">

# ✦ SteelTemple SkywardTears

### The Legend of Zelda: Tears of the Kingdom — Switch 2 Edition, running natively on Windows PC

*A native static recompilation of the Nintendo Switch 2 Edition (`v1.4.3`), powered by a **Pure-Rust** toolchain — not an emulator.*

[![Platform](https://img.shields.io/badge/platform-Windows%2010%20%7C%2011-0078D6?style=for-the-badge&logo=windows&logoColor=white)](#-requirements)
[![Pure Rust](https://img.shields.io/badge/pipeline-Pure%20Rust%20%28Zero%20Python%20%C2%B7%20Zero%20.NET%29-DEA584?style=for-the-badge&logo=rust&logoColor=black)](#-pure-rust-pipeline)
[![Vulkan](https://img.shields.io/badge/Vulkan-1.3-AC162C?style=for-the-badge&logo=vulkan&logoColor=white)](#-pure-rust-pipeline)
[![Edition](https://img.shields.io/badge/Switch%202%20Edition-v1.4.3-38D9FF?style=for-the-badge&labelColor=0B1324)](#-quick-start)
[![Release](https://img.shields.io/badge/release-0.2.0-F4CC60?style=for-the-badge&labelColor=0B1324)](https://github.com/STS78721/SkywardTears/releases/tag/0.2.0)
[![License](https://img.shields.io/badge/license-GPL--3.0%2B-blue?style=for-the-badge)](#-credits--licence)

**[Quick start](#-quick-start)** · **[Pure-Rust Pipeline](#-pure-rust-pipeline)** · **[Highlights](#-highlights)** · **[Status](#-status-020)** · **[Changelog](CHANGELOG.md)** · **[Report an Issue](https://github.com/STS78721/SkywardTears/issues)**

</div>

---

> [!IMPORTANT]
> **No game files are included.** You need your own legally dumped copy of **The Legend of Zelda: Tears of the Kingdom — Nintendo Switch 2 Edition (`v1.4.3`, Title ID `0400F2C0115B6001`)** as either a `.nup` container or extracted `ExeFS` and `RomFS` folders. This repository contains only the recompiler, native runtime, launcher, and setup wizard.

> [!NOTE]
> **Early Access (`0.2.0`) & Issue Reports Welcome:** `0.2.0` introduces the complete **Pure-Rust** setup/build/shader/launcher pipeline, eliminates teleport black flickers, removes synchronous pipeline-compile stutters, and significantly tightens frame pacing. A few minor **NVIDIA DLSS** edge-case inconsistencies remain under active refinement — if you spot visual quirks, upscaler edge cases, or hardware-specific issues, please **[open a GitHub Issue](https://github.com/STS78721/SkywardTears/issues)** with your GPU model, driver version, settings, and `logs/totk.log`.

> [!TIP]
> **Clean Zero-Config Defaults:** SteelTemple SkywardTears ships with zero developer `.ini` files or personal playtest settings. First launch starts safely at `1920x1080` Windowed, Switch 2 Original (`1440p`) output canvas, AMD FSR 1.0 (`Quality`), `DLSS AI Model = auto`, Stock Shadows (`1x`), Frame Generation Off, `60 FPS` pacing, async non-blocking pipeline compilation (`pipe_skip = fullscreen`), and automatic Windows language detection across all 15 supported languages. Adjust resolution up to native `4K (2160p)`, NVIDIA DLSS 4 / 4.5, Intel XeSS, Frame Generation, shadows, and controls anytime inside **SkywardLauncher** or the in-game `F1` menu.

## 🦀 Pure-Rust Pipeline

Starting in **`0.2.0`**, the entire setup, lifting, shader translation, build orchestration, and launcher stack runs on compiled native **Rust** binaries — **zero Python runtime, zero `.py` scripts, and zero `.NET` dependencies** ship to your PC.

```mermaid
flowchart LR
    A["Your Switch 2 v1.4.3 dump<br/>.nup or ExeFS + RomFS"] --> B["st-recomp.exe (Rust)<br/>NUP unpack · SHA-256 verify<br/>RomFS pack · ARM64 → C lifter"]
    B -->|"~2s for 279,400 funcs"| C["Generated C<br/>main · subsdk0 · sdk"]
    C --> D["Bundled LLVM Clang + Ninja<br/>Native x86-64 build"]
    E["libtotkrt.a (C/C++)<br/>NVN 2 on Vulkan 1.3 · GPL<br/>DLSS / FSR / XeSS / FG · Horizon OS"] --> F["totk.exe ✦"]
    D --> F
    G["ns2_xlate.exe (Rust)<br/>Ampere SM86 → SPIR-V<br/>live & prewarmed shaders"] --> F
    H["SkywardLauncher.exe (Rust / egui)<br/>Celestial UI · Settings · Updater<br/>Mod & Save Manager"] --> B
    H --> F
```

| Pipeline Stage | Component | Language | What It Does |
|---|---|---|---|
| **Setup & Unpack** | `st-recomp.exe` | **Rust** | Unpacks `.nup` containers, verifies all 5 Switch 2 `v1.4.3` ExeFS SHA-256 hashes, packs `romfs.bin` + binary index |
| **Static ARM64 Lifter** | `st-recomp.exe` (`st-lifter`) | **Rust** | Statically lifts all **279,400** ARM64 functions across `main`, `subsdk0`, and `sdk` to C in **~2 seconds** (over **12× faster** than `0.1.0`) |
| **Shader Compiler** | `ns2_xlate.exe` (`st-sm86-spirv`) | **Rust** | Translates Switch 2 Ampere (`SM86`) shaders into optimized Vulkan 1.3 SPIR-V (`0` failed shaders) |
| **Desktop Launcher** | `SkywardLauncher.exe` (`egui`) | **Rust** | Instant-boot native GPU-accelerated launcher with animated Celestial astrolabe theme, full graphics/input settings, built-in updater, and save backup vault |
| **Setup Wizard** | `Full-Setup-Wizard.exe` | **Native C++ (MSVC)** | Hardened single-EXE user-space installer (no admin required) with clean `0.1.0 → 0.2.0` legacy file cleanup |
| **Compiled Game & Runtime** | `totk.exe` + `libtotkrt.a` | **Lifted C + C/C++** | Native Windows x86-64 executable compiled locally via bundled LLVM-MinGW + Ninja (`0` interpreter, `0` JIT) |

## ✨ Highlights

<table>
<tr>
<td width="50%" valign="top">

### ⚡ Stutter-Free Async Pipelines & Tight Frame Pacing
- **Zero-stall Graphics Pipeline Libraries (`pipe_skip = fullscreen`):** New full-screen, shadow, and post-teleport shaders compile on background GPL worker threads and fast-link in `0.01 ms` instead of blocking the render thread for 100–228 ms.
- **Short Kernel Wait Spin (`kspin_us = 20`):** Eliminates OS thread-wakeup jitter on microsecond waits (automatically disabled on systems with fewer than 6 logical CPUs).
- **64 MiB VMA Texture & Buffer Pools + 256 MiB Cap:** Dedicated 64 MiB texture and buffer memory blocks with background headroom pre-allocation and an automatic 256 MiB released-texture cap keep VRAM lean and prevent allocation hitches during fast travel.
- **Leaner Lifted FP Fast Paths & All-Vendor Recorder:** Trimmed redundant FPCR checks across lifted math helpers and enabled the background Vulkan command recorder thread by default across NVIDIA, AMD, and Intel GPUs.

### 🖼️ True 4K Canvas + AAA Super Resolution
Choose **Original (`1440p`)**, **`1080p`**, **`1440p`**, or **native `4K (2160p)`** canvas and HUD, paired with live 3D internal resolution presets (**Native / DLAA 100%**, **Quality 67%**, **Balanced 58%**, **Performance 50%**, **Ultra Performance 33%**):
- **NVIDIA DLSS Super Resolution** (DLSS 4 Preset K & DLSS 4.5 Preset M/L with `auto` per-tier model selection or manual override, full-canvas rendering, and automatic mip-bias tuning).
- **AMD FidelityFX FSR 1.0** with RCAS sharpening (strictly disabled when DLSS or XeSS is active).
- **Intel XeSS** runtime upscaling on supported GPUs.

</td>
<td width="50%" valign="top">

### 🎞️ Upgraded Optical-Flow Frame Generation & Reflex
- **Zero Teleport Black Flickers:** Added a workgroup-uniform 5-tap macro scene-cut & black-fade guard in `fg_interp.comp`, synchronized history resets across loading screens and camera cuts, and removed the black-clear swapchain fallback.
- **~6× Faster 4K Optical-Flow Compute Shader:** Shared `2×2` pixel-quad motion search with diamond refinement preserves native-4K per-pixel warping and sharp static HUD elements while eliminating GPU frametime spikes during fast camera pans at `FG 3x / 4x / 6x`.
- **NVIDIA Reflex** / **AMD Anti-Lag 2** low-latency pacing and **Smart Shadow Scaling (`1x`–`4x`)**.

### ✦ Celestial Switch 2 Identity, Controls & All 15 Languages
- Press **F1** or **Esc** (or **Back + Y** on a controller) for the **SkywardTears Switch 2 Edition** overlay in deep sapphire, sky-azure, and sacred gold (plus Dark and Light themes), live frametime/FG telemetry, analog stick sensitivity sliders, cheats, Amiibo manager, and instant saving to `totk.ini`.
- Automatic Windows locale matching across all **15** Switch 2 Edition languages (`en-US`, `en-GB`, `ja`, `fr`, `fr-CA`, `de`, `it`, `es`, `es-419`, `nl`, `pt-BR`, `ru`, `ko`, `zh-Hans`, `zh-Hant`), with clean `en-US` fallback for unsupported system locales.
- Full support for Switch / Switch 2 Pro, DualSense, Xbox controllers (with selectable prompts), motion/gyro, keyboard & mouse, local mod loading, and timestamped save backups.

</td>
</tr>
</table>

## 📊 Status (`0.2.0`)

| Area | State |
|---|---|
| Pure-Rust toolchain (`st-recomp`, `ns2_xlate`, `SkywardLauncher`, zero Python / `.NET`) | ✅ Shipped (`0.2.0`) |
| Boot, menus, Sky Islands, Surface & Depths 3D gameplay (60 FPS target) | ✅ Playable |
| Grass cutting, fire ignition & world terrain physics | ✅ Working |
| Async non-blocking shader/pipeline compilation & 64 MiB VMA pools | ✅ Working |
| Teleport / loading transitions & 4K optical-flow Frame Generation (`2x`–`6x`) | ✅ Fixed & optimized (`0.2.0`) |
| Native `1080p` / `1440p` / `2160p (4K)` canvas & HUD, Smart Shadows (`1x`–`4x`), Reflex | ✅ Working |
| AMD FSR 1.0 & Intel XeSS | ✅ Working |
| NVIDIA DLSS 4 / 4.5 Super Resolution | ⚠️ Playable — minor edge-case inconsistencies still being refined |
| Audio, saves, Amiibo, mods & all 15 languages | ✅ Working |
| Online services | ❌ Not supported, by design |

## 🚀 Quick start

**1. Install or Update SteelTemple SkywardTears (`0.2.0`)**

Download **`0.2.0`** from the **[Releases page](https://github.com/STS78721/SkywardTears/releases/tag/0.2.0)**:
- **New Install:** Run **`SteelTemple-SkywardTears-0.2.0-Full-Setup-Wizard.exe`** (no administrator rights required), or extract **`SteelTemple-SkywardTears-0.2.0-Portable-StandAlone.zip`**.
- **Upgrading from `0.1.0`:** Run the `0.2.0` Setup Wizard over your existing folder or extract **`SteelTemple-SkywardTears-0.2.0-Update.zip`** — your saves, mods, dump, and `totk.ini` are preserved while legacy `0.1.0` Python files are cleaned up automatically.

**2. Set up from your Switch 2 Edition `v1.4.3` dump**

Open **SkywardLauncher** → **SETUP FROM DUMP**, then choose one of:
- a **`.nup`** container (combined, or split base + `1.4.3` update in the same folder),
- an extracted dump folder (`ExeFS` + `RomFS`, or NUP `updates\<ver>` tree), or
- your **`ExeFS`** and **`RomFS`** folders directly.

Click **VERIFY & BUILD TOTK.EXE**. `st-recomp.exe` verifies all 5 Switch 2 `v1.4.3` ExeFS SHA-256 hashes (`main`, `main.npdm`, `rtld`, `sdk`, `subsdk0`), packs RomFS, lifts all 3 ARM64 modules (`main`, `subsdk0`, `sdk`) to C in ~2 seconds, compiles and links `totk.exe` natively via bundled LLVM Clang and Ninja, and warms initial shaders.

**3. Play:** click **PLAY SKYWARDTEARS** (or launch `totk.exe` directly).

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

## 🙏 Credits & licence

Built with **SteelTemple-RS** (Pure-Rust lifter, SM86-to-SPIR-V shader compiler, and `egui` launcher), **Universal NS2 to PC**, **Eglantine**, **Ryujinx**, **SDL3**, **Dear ImGui**, **Vulkan Memory Allocator (VMA)**, **libopus**, **libvpx**, **dav1d**, **zstd**, **FidelityFX FSR**, **NVIDIA Streamline / DLSS**, and **Intel XeSS**.

Licensed under the **GNU GPL v3 or later** (see [`LICENSE`](LICENSE)); permissive and third-party notices are preserved in [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).

---

<div align="center">

<sub>The Legend of Zelda: Tears of the Kingdom and Nintendo Switch 2 are trademarks of Nintendo. This is an unofficial non-commercial fan research project, not affiliated with or endorsed by Nintendo. Please support the official release.</sub>

</div>
