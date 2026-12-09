# Changelog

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
