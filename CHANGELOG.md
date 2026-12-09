# Changelog

## SteelTemple SkywardTears 0.2.0 — Pure-Rust Pipeline & Stutter / Frame-Pacing Overhaul

Major `0.2.0` release migrating the entire setup, lifting, shader translation, and launcher pipeline to **Pure Rust** (zero Python runtime, zero `.py` files, zero `.NET` dependencies), eliminating teleport black flickers, removing synchronous pipeline-compile stutters, and significantly improving 4K Frame Generation performance and frametime consistency.

■ Pure-Rust Toolchain & Launcher

- **100% Native Rust Build & Setup Pipeline (`st-recomp.exe`):** Replaced the bundled Python runtime and scripts with a single compiled Rust CLI handling `.nup` extraction, ExeFS SHA-256 verification, RomFS packing, ARM64-to-C static lifting, and Ninja/LLVM build orchestration.
- **12× Faster Static Lifting:** Lifting all **279,400** ARM64 functions across `main`, `subsdk0`, and `sdk` now completes in **~2 seconds** (down from ~26 seconds in `0.1.0`).
- **Pure-Rust Ampere SM86 Shader Compiler (`ns2_xlate.exe`):** Translates Switch 2 shaders directly to Vulkan 1.3 SPIR-V with zero external runtime dependencies.
- **Native Rust `egui` Launcher (`SkywardLauncher.exe`):** Rebuilt from the ground up with instant startup, animated Celestial Switch 2 astrolabe background, full AAA display/upscaling/Frame Generation/Reflex/Shadow/stick-sensitivity settings, built-in updater, mod & save management, and automatic cleanup of legacy `0.1.0` Python files on upgrade.
- **Hardened Single-EXE Setup Wizard:** Smaller (`~82 MiB`), faster native MSVC installer (`SteelTemple-SkywardTears-0.2.0-Full-Setup-Wizard.exe`) with clean `0.1.0 → 0.2.0` in-place upgrade support preserving saves, mods, and `totk.ini`.

■ Teleport Black-Flicker Fixes & 6× Faster 4K Frame Generation

- **Eliminated Teleport & Cut Black Flickers:**
  - Added a workgroup-uniform 5-tap macro scene-cut & black-fade guard in `fg_interp.comp` plus tightened per-pixel cut thresholds (`0.34 -> 0.24`), ensuring teleports, loading fades, and camera/menu cuts output clean real frames without warping or half-black flashes.
  - Synchronized Frame Generation history resets and DLSS temporal resets cleanly across 3D↔loading-screen transitions and camera cuts.
  - Checked Frame Generation history readiness *before* acquiring a swapchain image and replaced the black-clear fallback in `gfx_present.c` with a clean current-frame blit.
- **~6× Faster 4K Optical-Flow Compute Shader:** Moved the coarse-to-fine optical-flow search to shared `2×2` pixel quads with diamond refinement while keeping full native-4K per-pixel warping and static HUD protection — removing heavy 4K GPU frametime spikes during camera movement with `FG 2x / 3x / 4x / 6x`.

■ Stutter Elimination, Frametime Consistency & VRAM Management

- **Eliminated 100–228 ms Synchronous Pipeline Stalls:**
  - Defaulted async pipeline skip policy to `pipe_skip = fullscreen` so background Graphics Pipeline Library workers compile new shaders and fast-link them (`0.01 ms`) without freezing gameplay.
  - Removed forced synchronous waits on shadow passes and reduced the `pipe_skip = any` fallback cap from `300 ms` to `50 ms`.
  - Updated target-history tracking (`tfr_first` + recurring scene/shadow detection) so the first gameplay frame returning after a teleport loading screen never stalls `150 ms` as a one-shot draw while preserving first-time LUT, volume, and item-icon generation.
- **Short Kernel Wait Spin (`kspin_us = 20`):** Briefly polls before sleeping on microsecond kernel waits (auto-disabled below 6 logical CPUs) to eliminate OS wake-up jitter.
- **64 MiB VMA Texture & Buffer Pools + 256 MiB Released-Texture Cap:** Dedicated `64 MiB` VMA texture pool (`tex_block_mib = 64`), `64 MiB` default buffer/image blocks (`vma_block_mib = 64`), device-local headroom pre-allocation, and a `256 MiB` cap on idle released textures (`tex_released_mib = 256`) cut VRAM fragmentation and allocation hitches during fast travel.
- **Cheaper Lifted FPCR Fast Paths:** Eliminated redundant denormal flushes on compares and folded directed rounding checks into the slow-result branch across all lifted modules.
- **GPU Command Recorder Enabled Across All Vendors:** The background Vulkan command recorder thread (`vk_recorder = 1`) is now enabled by default on AMD GPUs as well as NVIDIA and Intel.

■ Known Issues

- A few minor NVIDIA DLSS Super Resolution edge-case inconsistencies remain under active investigation and will be refined in upcoming point releases. Please open a GitHub Issue with your GPU, driver version, settings, and `logs/totk.log` to help track down hardware-specific issues.
- Online features are not supported.

---

## SteelTemple SkywardTears 0.1.0 — Initial Early Release

First public early release of **SteelTemple SkywardTears**, bringing *The Legend of Zelda: Tears of the Kingdom — Nintendo Switch 2 Edition* (`v1.4.3`, Title ID `0400F2C0115B6001`) natively to Windows PC with a standalone Setup Wizard, **SkywardLauncher**, Vulkan 1.3 renderer, AAA upscaling & frame generation controls, and clean hardware-agnostic defaults.

> **Early Release Notice:** The game is playable today at 60 FPS with native 4K canvas support, DLSS/FSR/XeSS upscaling, and Frame Generation, but as an initial `0.1.0` release you may still encounter occasional visual quirks, first-time shader translation stutters, or GPU/driver edge cases across different hardware setups.

■ Highlights

- **Native Switch 2 Edition Recompilation (`totk.exe`):** Ahead-of-time ARM64-to-C lifting across all **279,400** functions in `main`, `subsdk0`, and `sdk`, compiled locally on your PC with bundled LLVM-MinGW and Ninja (`0` unsupported instructions, `0` unimplemented NVN calls).
- **True 4K Canvas & Live AAA Super Resolution:** Choose `Original (1440p)`, `1080p`, `1440p`, or native `4K (2160p)` canvas & HUD with live 3D internal resolution presets (`Native / DLAA 100%`, `Quality 67%`, `Balanced 58%`, `Performance 50%`, `Ultra Performance 33%`).
  - **NVIDIA DLSS Super Resolution:** Full-canvas DLSS 4 (Preset K) and DLSS 4.5 (Preset M/L) with automatic per-tier model selection (`auto`, never forced), manual model override, proper EASU pass bypass for crisp uncropped 4K output, and automatic mip-bias compensation.
  - **AMD FidelityFX FSR 1.0:** Clean spatial upscaling with adjustable RCAS sharpening (strictly disabled when DLSS or XeSS is selected).
  - **Intel XeSS:** Runtime-detected XeSS upscaling on supported GPUs.
- **Frame Generation & Low-Latency Pacing:** Supports NVIDIA DLSS Frame Generation (`2x`–`4x`, plus `6x` on RTX 50 series) and GPU optical-flow Frame Generation with live overlay badge (`FG 2x/3x/4x/6x`), paired with NVIDIA Reflex / AMD Anti-Lag 2 low-latency pacing.
- **Smart Shadow Quality (`1x`–`4x`) & World Gameplay Fixes:** Per-tier shadow resolution scaling boosts near and mid-cascade shadow crispness while capping distant shadow atlases to avoid VRAM spikes; grass cutting, fire ignition, terrain interaction, and 60 FPS game-speed pacing work cleanly.
- **Celestial Switch 2 Identity, Setup Wizard & SkywardLauncher:** Bespoke sapphire, sky-azure, and sacred-gold visual identity across the Setup Wizard (`SteelTemple-SkywardTears-0.1.0-Full-Setup-Wizard.exe`), **SkywardLauncher**, and in-game `F1` menu (including customizable analog stick sensitivity, Amiibo manager, cheats, mod loader, and save backup vault).
- **All 15 Languages & Clean Zero-Config Defaults:** Starts safely at `1920x1080` Windowed, `Original (1440p)` canvas, FSR Quality, `DLSS AI Model = auto`, Stock Shadows (`1x`), Frame Generation Off, `60 FPS`, and automatic Windows locale detection across all 15 Switch 2 languages (`pt -> pt-BR`, unsupported locales -> `en-US`) with zero personal `.ini` settings bundled.

■ Known Issues (Early Release)

- First-time traversal into new areas or effects triggers one-time shader translation and pipeline compilation before the local shader cache warms up.
- Visual edge cases and performance variations may still occur across different GPU vendors and driver versions.
- Online features are not supported.

■ Install & Update

- **New install:** Run `SteelTemple-SkywardTears-0.1.0-Full-Setup-Wizard.exe`, open **SkywardLauncher** → **SETUP FROM DUMP**, select your Switch 2 Edition `v1.4.3` `.nup` container or `ExeFS`/`RomFS` folders, click **VERIFY & BUILD TOTK.EXE**, and press **PLAY SKYWARDTEARS**.
- **Portable:** Extract `SteelTemple-SkywardTears-0.1.0-Portable-StandAlone.zip` anywhere and run `SkywardLauncher.exe`.
- **Update:** Future updates apply cleanly through **SkywardLauncher**'s built-in updater or `Update.zip` while preserving your dump, saves, mods, and `totk.ini`.
