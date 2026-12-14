<div align="center">

<img src="runtime/totk.png" width="128" alt="SteelTemple SkywardTears icon">

# ✦ SteelTemple SkywardTears

### The Legend of Zelda: Tears of the Kingdom — Switch 2 Edition, running natively on Windows PC, Linux & Steam Deck

*A native static recompilation of the Nintendo Switch 2 Edition (`v1.4.3`), powered by a **Pure-Rust** toolchain — not an emulator.*

[![Platform](https://img.shields.io/badge/platform-Windows%2010%2F11%20%7C%20Linux%20%7C%20Steam%20Deck-0078D6?style=for-the-badge&logo=linux&logoColor=white)](#-requirements)
[![Pure Rust](https://img.shields.io/badge/pipeline-Pure%20Rust%20%28Zero%20Python%20%C2%B7%20Zero%20.NET%29-DEA584?style=for-the-badge&logo=rust&logoColor=black)](#-pure-rust-pipeline)
[![Vulkan](https://img.shields.io/badge/Vulkan-1.3%20%2F%201.4%20Auto-AC162C?style=for-the-badge&logo=vulkan&logoColor=white)](#-pure-rust-pipeline)
[![Edition](https://img.shields.io/badge/Switch%202%20Edition-v1.4.3-38D9FF?style=for-the-badge&labelColor=0B1324)](#-quick-start)
[![Release](https://img.shields.io/badge/release-0.3.0-F4CC60?style=for-the-badge&labelColor=0B1324)](https://github.com/STS78721/SkywardTears/releases/tag/0.3.0)
[![License](https://img.shields.io/badge/license-GPL--3.0%2B-blue?style=for-the-badge)](#-credits--licence)

**[Quick start](#-quick-start)** · **[Pure-Rust Pipeline](#-pure-rust-pipeline)** · **[Highlights](#-highlights)** · **[Status](#-status-030)** · **[Changelog](CHANGELOG.md)** · **[Report an Issue](https://github.com/STS78721/SkywardTears/issues)**

</div>

---

> [!IMPORTANT]
> **No game files are included.** You need your own legally dumped copy of **The Legend of Zelda: Tears of the Kingdom — Nintendo Switch 2 Edition (`v1.4.3`, Title ID `0400F2C0115B6001`)** as either a `.nup` container or extracted `ExeFS` and `RomFS` folders. This repository contains only the recompiler, native runtime, launcher, and setup wizard.

> [!NOTE]
> **What's New in `0.3.0`:** Major storage, **native Linux & Steam Deck `x86_64.AppImage`**, all-vendor graphics/frame-generation, shader-pipeline, and stability milestone! Adds **direct in-place `.nup` RomFS loading (`TOTKRFS2`)** (zero ~18 GB disk duplication when installing from a `.nup`), **native Linux / Steam Deck Pure-Rust AppImage support** (Steam Runtime 3 Sniper glibc 2.31, FFmpeg H.264 cutscenes, and AMD FSR 4.1.2 / 3.1.6 bridge), the **complete all-vendor upscaling, frame generation, and low-latency stack** (**NVIDIA DLSS 4/4.5** + **DLSS-G `2×`–`6×`** + **Reflex**, **AMD FSR 4.1.2 ML / FSR 3.1.6** + **AMD Native Vulkan FSR FG (`4.0/3.1`)** + **Anti-Lag 2**, **Intel XeSS** + **Intel XeSS-FG 3.0 (DX12 Interop)** + **Intel XeLL**, **Universal Compute Optical-Flow FG**, **AMD FSR 1.0**, **NVIDIA NIS**, **MAKO**, and **Experimental Pure-Vulkan Frame Warp** — off by default), **100.00% Pure-Rust offline Switch 2 shader prewarming** (all `54,289` TotK shaders, including NVN2 `.sharcb` `agl` lighting/post-processing shaders) packed automatically into a **single `shader-cache/shader-cache.pack` (`TKSPACK1`)** archive (`219,598` loose files → `1` file, `70 ms` boot load), long-session render-target OOM recovery, permanent fixes for **OLED VRR movement brightness flicker** (near-plane-invariant DLSS camera-cut detection + GPU-timestamp-paced `8.33 ms` Optical-Flow FG scanout), **bow-zoom grey-fog corruption**, **DLSS 4.5 Transformer Gen 2 (`Preset M`) `64×64` black-tile flashes**, **red Inventory flash frames**, and **NVIDIA `nvoglv64` GPL `OpKill` & `IABS` driver crashes**, automatic **Vulkan 1.4 fast-path**, and **universal SSE4.2 (`x86-64-v2`) & auto-AVX2 (`x86-64-v3`) CPU support**. If you hit an edge case, please **[open a GitHub Issue](https://github.com/STS78721/SkywardTears/issues)** with your GPU model, driver version, settings, and `logs/totk.log`.

> [!TIP]
> **Clean Zero-Config Defaults:** SteelTemple SkywardTears ships with zero developer `.ini` files or personal playtest settings. First launch starts safely at `1920x1080` Windowed, Switch 2 Original (`1440p`) output canvas, tear-free V-Sync (`vk_present = fifo`), AMD FSR 1.0 (`Quality`), `DLSS AI Model = auto`, Stock Shadows (`1x`), Frame Generation Off (`fg_mode = off`), Reflex / Anti-Lag 2 / XeLL Off, Frame Warp (Experimental) Off (`framewarp = 0`), `memory = auto` (`mirror` on discrete GPUs, `import` on iGPU/UMA), `60 FPS` pacing, async non-blocking pipeline compilation (`pipe_skip = fullscreen`), and automatic Windows language detection across all 15 supported languages. Adjust resolution up to native `4K (2160p)`, NVIDIA DLSS 4/4.5, AMD FSR 4.1.2 ML / FSR 3.1.6, Intel XeSS, NVIDIA NIS, MAKO, multi-vendor Frame Generation, low latency, shadows, and controls anytime inside **SkywardLauncher** or the in-game `F1` menu.

## 🦀 Pure-Rust Pipeline

Starting in **`0.2.0`**, the entire setup, lifting, shader translation, build orchestration, and launcher stack runs on compiled native **Rust** binaries — **zero Python runtime, zero `.py` scripts, and zero `.NET` dependencies** ship to your PC.

```mermaid
flowchart LR
    A["Your Switch 2 v1.4.3 dump<br/>.nup or ExeFS + RomFS"] --> B["st-recomp.exe (Rust)<br/>NUP unpack · SHA-256 verify<br/>RomFS pack · ARM64 → C lifter"]
    B -->|"~2s for 279,400 funcs"| C["Generated C<br/>main · subsdk0 · sdk"]
    C --> D["Bundled LLVM Clang + Ninja<br/>Auto x86-64-v2 / v3 native build"]
    E["libtotkrt.a (C/C++)<br/>NVN 2 on Vulkan 1.4 / 1.3 Auto · GPL · TOTKRFS2<br/>DLSS 4/4.5 · FSR 4/3.1 · XeSS · FSR FG · XeSS-FG · XeLL"] --> F["totk.exe ✦"]
    D --> F
    G["ns2_xlate.exe (Rust)<br/>Ampere SM86 → SPIR-V<br/>100% prewarm → shader-cache.pack"] --> F
    H["SkywardLauncher.exe (Rust / egui)<br/>Celestial UI · Settings · Updater<br/>Mod & Save Manager"] --> B
    H --> F
```

| Pipeline Stage | Component | Language | What It Does |
|---|---|---|---|
| **Setup & Direct `.nup`** | `st-recomp.exe` | **Rust** | Indexes `.nup` containers directly in-place (`TOTKRFS2`, zero ~18 GB RomFS duplication), verifies all 5 Switch 2 `v1.4.3` ExeFS SHA-256 hashes, and supports `TOTKRFS1` folder dumps |
| **Static ARM64 Lifter** | `st-recomp.exe` (`st-lifter`) | **Rust** | Statically lifts all **279,400** ARM64 functions across `main`, `subsdk0`, and `sdk` to C in **~2 seconds** (over **12× faster** than `0.1.0`) |
| **Shader Compiler & Pack** | `ns2_xlate.exe` + `st-recomp.exe` | **Rust** | Scans **100.00%** of Switch 2 TotK shaders (`54,289` programs including NVN2 `.sharcb` `agl` shaders), compiles SM86 → SPIR-V with NVIDIA `IABS` & `OpKill` safety passes, warms the GPU driver cache, and folds all loose files into a single `shader-cache.pack` (`TKSPACK1`) |
| **Desktop Launcher** | `SkywardLauncher.exe` (`egui`) | **Rust** | Instant-boot native GPU-accelerated launcher with animated Celestial astrolabe theme, 1-click shader prewarm + `.pack`, full graphics/input settings, built-in updater, and save backup vault |
| **Setup Wizard** | `Full-Setup-Wizard.exe` | **Native C++ (MSVC)** | Hardened single-EXE user-space installer (no admin required) with clean in-place upgrade support |
| **Compiled Game & Runtime** | `totk.exe` + `libtotkrt.a` | **Lifted C + C/C++** | Native Windows x86-64 executable with automatic **Vulkan 1.4** fast-path (`maintenance5/6`, `indexTypeUint8`) and universal SSE4.2 (`x86-64-v2`) runtime library (`0` interpreter, `0` JIT) |

## ✨ Highlights

<table>
<tr>
<td width="50%" valign="top">

### ⚡ Vulkan 1.4 Fast-Path, 100% Shader Prewarm & Single-File `.pack`
- **100.00% Offline Shader Prewarm + `shader-cache.pack` (`TKSPACK1`):** Pure-Rust `st-recomp prewarm-shaders` scans all `54,289` Switch 2 TotK shaders (including NVN2 `BAHS` `.sharcb` `agl` lighting/post-processing shaders) in `~1.3 s`, merges existing gameplay answers, warms the GPU driver GPL cache (`0` failures), and automatically packs `219,598` loose files into a single `shader-cache/shader-cache.pack` (`70 ms` boot load).
- **Automatic Vulkan 1.4 Fast-Path (`1.3` Auto-Fallback):** Activates `maintenance5` inline shader modules, `maintenance6`, and zero-copy `indexTypeUint8` byte index buffers across all Vulkan 1.4 GPUs while safely guarding `hostImageCopy` on non-ReBAR / NVIDIA discrete cards (`TOTK_VK14=0` kill switch).
- **Frametime & Stutter Elimination:** Piggybacked zero-round-trip async small/pitch texture readbacks (`wb_at_fence`), fence-tracked `pool_fini`, coalesced async save commits, VRAM-aware ASTC BC1 auto-compression, 256 MiB reusable staging pool, `64 MiB` VMA pools, and `kspin_us = 20`.
- **Universal SSE4.2 (`x86-64-v2`) & Auto-AVX2 (`x86-64-v3`) CPUs:** Shipped `libtotkrt.a` targets `x86-64-v2` (`0` unguarded AVX/BMI instructions) while `st-recomp.exe` auto-detects AVX2+FMA at build time (`ST_CPU_ARCH=v2|v3`).

### 🖼️ True 4K Canvas + All-Vendor Super Resolution
Choose **Original (`1440p`)**, **`1080p`**, **`1440p`**, or **native `4K (2160p)`** canvas and HUD, paired with live 3D internal resolution presets (**Native / DLAA 100%**, **Quality 67%**, **Balanced 58%**, **Performance 50%**, **Ultra Performance 33%**):
- **NVIDIA DLSS 4 / 4.5 Super Resolution (Preset K & Transformer Gen 2 Preset M/L):** Fixed premature mid-scene `bloom_start()` probes (`c->level == 0` + size bounds) and camera discontinuity resets, eliminating `64×64` black-tile flashes on jumps/camera shifts and restoring continuous 300+/300+ DLSS evaluations (`0` jitter holds).
- **AMD FSR 4.1.2 ML & FSR 3.1.6 Temporal (`vk_fsr4.cpp`):** FidelityFX SDK 2.4.0 native Vulkan temporal upscaling with RDNA 4 FP8 / RDNA 3–2 INT8 / universal INT8 Lite stand-in and automatic FSR 3.1.6 fallback.
- **Intel XeSS (`vk_xess.cpp`), AMD FSR 1.0, NVIDIA NIS & MAKO (`vk_upscale.c`):** Hardware XMX & universal DP4a Intel XeSS plus zero-DLL spatial compute scalers alongside **AMD FSR 1.0** (clean zero-config default).
- **Bow-Zoom & Inventory Visual Fixes:** Inline pool-bound aliased image initialization (`init_image_now()`) permanently eliminates bow-zoom grey-fog / texture corruption across command-buffer splits, and `slot_resolve()` format-compatibility guards eliminate red Inventory flash frames.

</td>
<td width="50%" valign="top">

### 🎞️ All-Vendor Frame Generation & Low Latency
- **AMD Native Vulkan FSR Frame Generation (`4.0/3.1`):** FidelityFX SDK 2.4.0 native Vulkan swapchain frame generation (`amd_fidelityfx_framegeneration_vk.dll`, `vk_fsr_fg.cpp`) with tear-free FIFO presentation and live toggling.
- **Intel XeSS-FG 3.0 & Intel XeLL (`libxess_fg.dll` + `libxell.dll`):** Lightweight Windows Vulkan → DX12 interop bridge (`vk_xefg.cpp`, zero link-time D3D12/DXGI dependencies) with optical-flow motion vectors, live `2×`–`4×` multiplier switching, and automatic/standalone **Intel Xe Low Latency (XeLL)** pacing.
- **NVIDIA DLSS Frame Generation (`2×`–`6×` MFG) & Universal Compute Optical-Flow FG:** Shared `2×2` pixel-quad optical-flow compute shader (~6× faster at 4K) with 5-tap macro scene-cut & black-fade guards, sharp static HUD protection, and seamless live switching between every FG mode.
- **NVIDIA Reflex (`VK_NV_low_latency2`), AMD Anti-Lag 2 (`VK_AMD_anti_lag`), Intel XeLL & Experimental Pure-Vulkan Frame Warp (Off by default)** plus **Smart Shadow Scaling (`1x`–`4x`)**.

### ✦ Celestial Switch 2 Identity, Controls & All 15 Languages
- Press **F1** or **Esc** (or **Back + Y** on a controller) for the **SkywardTears Switch 2 Edition** overlay in deep sapphire, sky-azure, and sacred gold (plus Dark and Light themes), live frametime/FG telemetry, analog stick sensitivity sliders, cheats, Amiibo manager, and instant saving to `totk.ini`.
- Automatic Windows locale matching across all **15** Switch 2 Edition languages (`en-US`, `en-GB`, `ja`, `fr`, `fr-CA`, `de`, `it`, `es`, `es-419`, `nl`, `pt-BR`, `ru`, `ko`, `zh-Hans`, `zh-Hant`), with clean `en-US` fallback for unsupported system locales.
- Full support for Switch / Switch 2 Pro, DualSense, Xbox controllers (with selectable prompts), motion/gyro, keyboard & mouse, local mod loading, and timestamped save backups.

</td>
</tr>
</table>

## 📊 Status (`0.3.0`)

| Area | State |
|---|---|
| Pure-Rust toolchain (`st-recomp`, `ns2_xlate`, `SkywardLauncher`, zero Python / `.NET`) | ✅ Shipped (`0.3.0`) |
| 100.00% offline Switch 2 shader prewarm (`54,289` shaders) + single-file `shader-cache.pack` (`TKSPACK1`) | ✅ Working (`0` failures) |
| Automatic Vulkan 1.4 fast-path (`maintenance5/6`, `indexTypeUint8`, safe `hostImageCopy` guard) | ✅ Working (`0` validation errors, auto-fallback to 1.3) |
| Universal SSE4.2 (`x86-64-v2`) & Auto-AVX2 (`x86-64-v3`) CPU support | ✅ Working |
| Boot, menus, Sky Islands, Surface & Depths 3D gameplay (60 FPS target) | ✅ Playable |
| Bow zoom, Inventory transitions, teleport & All-Vendor Frame Generation (`DLSS-G 2×–6×`, `AMD Native Vulkan FSR FG`, `Intel XeSS-FG`, `Compute Optical-Flow FG`) | ✅ Working (`0` grey-fog, `0` red/black flashes) |
| NVIDIA DLSS 4 (Preset K) & DLSS 4.5 Transformer Gen 2 (Preset M/L) | ✅ Working (`0` black-tile flashes, `0` jitter holds) |
| Native `1080p` / `1440p` / `2160p (4K)` canvas & HUD, Smart Shadows (`1x`–`4x`), FSR 4.1.2 / 3.1.6 / 1.0, XeSS, NIS, MAKO, Reflex, Anti-Lag 2, XeLL & Experimental Frame Warp | ✅ Working |
| Audio, saves, Amiibo, mods & all 15 languages | ✅ Working |
| Online services | ❌ Not supported, by design |

## 🚀 Quick start

**1. Install or Update SteelTemple SkywardTears (`0.3.0`)**

Download **`0.3.0`** from the **[Releases page](https://github.com/STS78721/SkywardTears/releases/tag/0.3.0)**:
- **Windows Setup Wizard (Recommended):** Run **`SteelTemple-SkywardTears-0.3.0-Full-Setup-Wizard.exe`** (no administrator rights required), or extract **`SteelTemple-SkywardTears-0.3.0-Portable-StandAlone.zip`**.
- **Linux / Steam Deck:** Download **`SteelTemple-SkywardTears-0.3.0-x86_64.AppImage`**, mark executable (`chmod +x SteelTemple-SkywardTears-0.3.0-x86_64.AppImage`), and launch it directly in Desktop Mode or add it to Steam.
- **Upgrading from `0.1.0` / `0.2.0`:** Open **SkywardLauncher** → **Check Updates** → **Update & Relink v0.3.0**, or extract **`SteelTemple-SkywardTears-0.3.0-Update.zip`** over your install — your saves, mods, dump, and `totk.ini` are preserved.

**2. Set up & Prewarm Shaders from your Switch 2 Edition `v1.4.3` dump**

Open **SkywardLauncher** → **SETUP FROM DUMP**, select your `.nup` container or extracted `ExeFS`/`RomFS` folders, and click **VERIFY & BUILD TOTK.EXE**. Optionally click **PREWARM SHADERS** to precompile all `54,289` Switch 2 shaders into a single `shader-cache/shader-cache.pack` file before play.

**3. Play:** click **PLAY SKYWARDTEARS** (or launch `totk.exe` directly).

## 🖥️ Requirements

| | Minimum | Recommended |
|---|---|---|
| OS | Windows 10 64-bit / Linux x86-64 (glibc 2.31+ / SteamOS) | Windows 11 64-bit / Steam Deck / Linux x86-64 |
| CPU | x86-64 with SSE4.2 (`x86-64-v2`; older Core / Xeon / FX supported) | 8+ cores with AVX2 (`x86-64-v3`, auto-enabled) |
| GPU | Vulkan 1.3, 8 GB VRAM | Vulkan 1.4-capable NVIDIA RTX 30/40/50 or AMD RX 6000/7000/9000, 12+ GB VRAM |
| RAM | 16 GB | 32 GB |
| Disk | ~35 GB free during setup | NVMe SSD |

## ⚙️ Settings

Press **F1** or **Esc** in-game, or configure before launch inside **SkywardLauncher → GRAPHICS & INPUT**. Settings save cleanly to `totk.ini` next to `totk.exe` (see [`totk.ini.example`](totk.ini.example) for every option), and any setting can also be overridden with `TOTK_` or `NS2_` environment variables.

## 🙏 Credits & licence

Part of the SteelTemple recomp family alongside **[WildWinds](https://github.com/STS78721/WildWinds)**, **[MKW-THWOMP](https://github.com/STS78721/MKW-THWOMP)**, **[YATMB](https://github.com/STS78721/YATMB)**, **[MTF-ShadowRacket](https://github.com/STS78721/MTF-ShadowRacket)**, **[SlowSeparation](https://github.com/STS78721/SlowSeparation)**, **[OOT-MASTERSWORD](https://github.com/STS78721/OOT-MASTERSWORD)**, **[dkb-BANANAS](https://github.com/STS78721/dkb-BANANAS)**, **[ORBIT](https://github.com/STS78721/ORBIT)**, **[SUNHOUND](https://github.com/STS78721/SUNHOUND)**, **[SMBWONDERBLOOM](https://github.com/STS78721/SMBWONDERBLOOM)**, **[BYEGUIDE](https://github.com/STS78721/BYEGUIDE)**, **[SteelTempleSanctum](https://github.com/STS78721/SteelTempleSanctum)**, and **[totk-pc-recomp-SteelTempleBuild](https://github.com/STS78721/totk-pc-recomp-SteelTempleBuild)**. Built on **SteelTemple-RS** (`st-recomp`, `st-sm86-spirv`, `st-launcher`), **Universal NS2 to PC**, **Eglantine** (Ampere SM86 shader lowering), **Ryujinx**, **SDL3**, **Dear ImGui**, **Vulkan Memory Allocator (VMA)**, **NVIDIA Streamline SDK**, **AMD FidelityFX SDK 2.4.0** (FSR 4 / 3.1 / FSR-FG & `ffx-vk-linux`), **Intel XeSS SDK** (XeSS / XeSS-FG / XeLL), **MAKO Spatial Scaler**, **FFmpeg (LGPL)**, **libopus**, **libvpx**, **dav1d**, and **zstd**.

Licensed under the **GNU GPL v3 or later** (see [`LICENSE`](LICENSE)); permissive and third-party notices are preserved in [`THIRD_PARTY_NOTICES.md`](THIRD_PARTY_NOTICES.md).

---

<div align="center">

<sub>The Legend of Zelda: Tears of the Kingdom and Nintendo Switch 2 are trademarks of Nintendo. This is an unofficial non-commercial fan research project, not affiliated with or endorsed by Nintendo. Please support the official release.</sub>

</div>
