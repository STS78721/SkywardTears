# Changelog

## SteelTemple SkywardTears 0.3.1 — Canonical Resolution & Automatic Temporal Upscaler Preset Standardization

Focused graphics-scaling quality and UI polish release aligning *SkywardTears* with the canonical SteelTemple resolution and temporal upscaler preset pipeline across Windows, Linux, and Steam Deck.

### Highlights

- **Spatial & Native Modes Now Render at True `100%` of Target Resolution:** Fixed a bug where spatial scalers (`AMD FSR 1.0`, `NVIDIA NIS`, `MAKO`) accidentally downscaled the 3D scene to `67%` under default settings — spatial and `Off` modes now render at `100%` of `NS2_RESOLUTION` (`3840×2160` at 4K, `2560×1440` at 1440p, `1920×1080` at 1080p).
- **Unified Automatic 6-Preset Temporal Upscaling (DLSS, FSR 4, FSR 3.1 & XeSS 2):**
  - Unified all four temporal upscalers onto the single **`Quality preset` (`NS2_UPSCALER_PRESET`)** control with all 6 presets (`Native / DLAA 100%`, `Ultra Quality 77%`, `Quality 67%`, `Balanced 59%`, `Performance 50%`, `Ultra Performance 33%`), eliminating the `NS2_XESS_QUALITY` desync and adding `Ultra Quality (77%)` to both the F1 menu and **SkywardLauncher**.
  - Temporal upscalers manage internal 3D render scale automatically from `Quality preset` with live `in × in → out × out` readouts in the F1 Graphics menu and zero duplicate/conflicting `3D render scale` rows.
- **Consistent `Original` Output Display Reporting:** Fixed `res_display_size()` so `nn::oe` / `nn::vi` consistently report the Switch 2 canvas resolution when `resolution = original` instead of shifting with upscaler presets.

---

## SteelTemple SkywardTears 0.3.0 — Direct `.nup` RomFS, Native Linux / Steam Deck AppImage, All-Vendor Graphics Stack, 100% Shader Prewarm `.pack` & OLED Flicker Fix

Major rendering, cross-platform (**Windows 10/11 + Linux / Steam Deck `x86_64.AppImage`**), storage, shader-pipeline, and stability milestone delivering **direct in-place `.nup` RomFS loading (`TOTKRFS2`)** (zero ~18 GB disk duplication), **native Linux / Steam Deck Pure-Rust AppImage support** (Steam Runtime 3 Sniper glibc 2.31, FFmpeg H.264 cutscenes, and bundled AMD FSR 4.1.2 / 3.1.6 bridge), the **complete all-vendor graphics, frame-generation, and low-latency stack** (**NVIDIA DLSS 4/4.5 + DLSS-G `2×`–`6×` + Reflex**, **AMD FSR 4.1.2 ML / FSR 3.1.6 + AMD Native Vulkan FSR FG (`4.0/3.1`) + Anti-Lag 2**, **Intel XeSS + Intel XeSS-FG 3.0 (DX12 Interop) + Intel XeLL**, **Universal Compute Optical-Flow FG**, **AMD FSR 1.0**, **NVIDIA NIS**, **MAKO**, and **Experimental Pure-Vulkan Frame Warp** — off by default), **100.00% offline Switch 2 shader prewarming** into a single **`shader-cache.pack` (`TKSPACK1`)** file, long-session OOM render-target recovery, **OLED VRR movement brightness-flicker**, bow-zoom & DLSS 4.5 fixes, automatic **Vulkan 1.4 fast-path**, and **universal SSE4.2 (`x86-64-v2`) CPU support**.

### Highlights

- **Native Linux & Steam Deck Pure-Rust AppImage (`SteelTemple-SkywardTears-0.3.0-x86_64.AppImage`):**
  - Full 100% Pure-Rust Linux / Steam Deck AppImage (zero Python, zero `.NET`, built against Steam Runtime 3 Sniper glibc 2.31) bundling `SkywardLauncher`, `st-recomp`, `ns2_xlate`, LLVM 23 + pruned Sniper sysroot, SDL3, LGPL FFmpeg 7.1 H.264 cutscene decoder (`dlopen`), and `bin/fsr4/libffx_vk_linux.so` + signed AMD FidelityFX SDK 2.4.0 DLLs for native AMD FSR 4.1.2 / 3.1.6 on Steam Deck & Linux.
- **Direct In-Place `.nup` RomFS Loading (`TOTKRFS2`):**
  - `runtime/romfs.c` now reads Switch 2 `.nup` packages directly in-place (including `CODEC_ZSTD` entries, overlay manifests, RESTBL, and HeapDef patches) with superblock + TOC SHA-256 verification and **zero ~18 GB RomFS duplication on disk**, while keeping 100% backward compatibility with existing `TOTKRFS1` `romfs_packed/` installations.
- **Complete All-Vendor Upscaling, Frame Generation & Low-Latency Stack:**
  - **AMD FSR 4.1.2 ML, AMD FSR 3.1.6 & AMD Native Vulkan FSR Frame Generation (`4.0/3.1`):** Bundled AMD FidelityFX SDK 2.4.0 (`amd_fidelityfx_loader_vk.dll`, `amd_fidelityfx_upscaler_vk.dll`, `amd_fidelityfx_framegeneration_vk.dll`) hooked into the 3D scene HDR color + depth + motion-vector pipeline (`vk_fsr4.cpp`) and native Vulkan proxy swapchain (`vk_fsr_fg.cpp`) with automatic RDNA 4 FP8 / RDNA 3–2 INT8 / universal INT8 Lite stand-in, automatic FSR 3.1.6 fallback, and tear-free FIFO frame generation.
  - **Intel XeSS, Intel XeSS-FG 3.0 (DX12 Interop) & Intel Xe Low Latency (`XeLL`):** Bundled `libxess.dll`, `libxess_fg.dll`, and `libxell.dll` with zero link-time D3D12/DXGI dependencies. `vk_xefg.cpp` bridges Vulkan → DX12 via shared NT memory/fence handles and present-stage GPU optical-flow motion vectors for live-toggleable `2×`–`4×` XeSS-FG and automatic or standalone **Intel XeLL** pacing (`xell = off|on`).
  - **NVIDIA DLSS 4 / 4.5 Super Resolution, DLSS Frame Generation (`2×`–`6×` MFG) & NVIDIA Reflex (`VK_NV_low_latency2`):** Full Transformer Gen 1 (Preset K) & Gen 2 (Preset M/L) support paired with Reflex pacing and seamless live toggling alongside **Universal Compute Optical-Flow FG**.
  - **NVIDIA NIS, MAKO & AMD FSR 1.0 Spatial Scalers (`vk_upscale.c`, `vk_fsr.c`):** Single-pass Vulkan compute scalers working on every Vulkan 1.3+ GPU with zero external DLLs (**AMD FSR 1.0** remains the clean fresh-install default).
  - **AMD Anti-Lag 2 (`VK_AMD_anti_lag`) & Experimental Pure-Vulkan Frame Warp (`vk_framewarp.c`, Off by default):** Hardware AMD low-latency pacing alongside explicit Experimental opt-in pure-Vulkan late camera reprojection (`~0.09 ms` at 4K, `framewarp = 0` by default).
- **Long-Session Render Target View OOM Hardening:**
  - Restricted attachment views to strict attachment-only `VkImageViewUsageCreateInfo`, added automatic released-texture OOM eviction retry (`vk_texture_evict_oom_locked`) and `img->format` fallback, and replaced mid-gameplay `rt_fatal` aborts with graceful attachment skipping.
- **100.00% Pure-Rust Offline Shader Prewarm & Single-File `shader-cache.pack` (`TKSPACK1`):**
  - Added Switch 2 NVN2 (`0xC9`) `BAHS` (`.sharcb`) extraction to `st-recomp.exe`, raising offline shader scan coverage from `89.54%` to **`100.00%`** (`54,289` unique programs scanned in `~1.3 s`, `2,456/2,456` match against live gameplay).
  - Automatically merges existing gameplay `shader-programs.bin` / `shader-answers.bin`, warms all variants into the GPU driver GPL cache in `8,000`-shader batches (`0` failed), removes temporary seed blobs, and folds all `219,598` loose files into a single `shader-cache/shader-cache.pack` (`70 ms` boot use-mask read, eliminating NTFS cluster bloat).
  - `SkywardLauncher.exe` now clears stale `shader-cache.pack` files automatically whenever `ns2_xlate.id` updates.
- **Pure-Rust Shader Compiler (`ns2_xlate.exe` / `st-sm86-spirv`) NVIDIA Stability Fixes:**
  - **Fixed NVIDIA `nvoglv64.dll` GPL Access Violation (`OpKill` Merge-Block Bug):** Added Pass 5 (`split_merge_block_kill`) in `opt.rs` so `OpKill` never terminates an `OpSelectionMerge`/`OpLoopMerge` merge block directly, preventing deterministic `0xc0000005` crashes during GPL pipeline compilation.
  - **Fixed NVIDIA 610–621 `IABS` `VK_ERROR_DEVICE_LOST`:** Rewrites `SAbs(x)` / `SMax(x, -x)` to bit-exact sign-multiply `x * ((x >> 31) | 1)`.
- **OLED VRR Brightness Flicker, Bow-Zoom Grey-Fog, DLSS 4.5 Transformer Gen 2 & Red Inventory Flash Fixes:**
  - **Eliminated OLED VRR Movement Brightness Flicker (`vk_dlaa.c`, `vk_backend.c`, `gfx_present.c`):** Replaced the clip-space `|m[10] - 1.0| > 0.35` camera-cut check (which falsely reset DLSS Transformer Gen 2 history & exposure during normal forward walking at tight near planes) with a near-plane-invariant world-space eye-teleport (`> 15 m`) + far-field view-direction detector (`0` false walking resets). Added `VkQueryPool` GPU-timestamp lead (`vk_present_fg_gpu_ns()`) and phase-locked `8.333 ms` grid pacing + zero-wait hitch recovery to Optical-Flow FG so 120 Hz WOLED VRR displays hold dead-even scanout (`8.28–8.33 ms`) without LFC dips on hitches.
  - **Fixed Bow-Zoom Grey-Fog / Texture Corruption (`vk_texture.c` `init_image_now()`):** Pool-bound aliased images created mid-frame now record `init_image()` inline at their exact replay position instead of time-travelling ahead of earlier passes across command-buffer splits (`0/27` grey frames across forced-split reproducers; `0` glitches across 780+ bow-zoom frames under DLSS Preset K, Transformer Gen 2 Preset M, and FSR, with `0` Vulkan validation errors).
  - **Fixed DLSS 4 / 4.5 `64×64` Black-Tile Flashes & Frame Starvation (`vk_dlaa.c`):** Tightened `bloom_start()` to reject mip `level != 0` downsamples and tiny mid-scene probes (`1×1` exposure, `12×1` sky LUT), locked `D.cam_addr` to the main G-buffer, and reset temporal history on abrupt projection jumps (`300+` continuous DLSS evals, `jitter holds = 0`, `0` black-tile flashes on Preset K & Preset M).
  - **Fixed Red Inventory Flash Frames (`vk_texture.c` `slot_resolve()`):** Added `slot_alias_compatible()` format/size/aspect checks and preserved in-flight released render targets so transient targets are never mis-aliased to single-channel `R8` textures (`0` red flashes across inventory opens).
- **Automatic Vulkan 1.4 Fast-Path, Frametime Polish & Universal SSE4.2 (`x86-64-v2`):**
  - Automatically negotiates Vulkan 1.4 (`maintenance5` inline shader modules, `maintenance6`, zero-copy `indexTypeUint8`, safe ReBAR/identical-memory guard on `hostImageCopy`) with seamless fallback to Vulkan 1.3 (`TOTK_VK14=0`).
  - Added piggybacked zero-round-trip async small/pitch texture readbacks (`wb_at_fence`), fence-tracked `pool_fini`, coalesced async save commits, VRAM-aware ASTC BC1 auto-compression, 256 MiB reusable staging pool, decoupled 2-stage blit/flip frame pacer with 4-slot optical-flow ring, and discrete-GPU `memory = import → auto` auto-repair + accurate F1 menu labels.
  - Shipped prebuilt `libtotkrt.a` targets **`x86-64-v2` (SSE4.2)** (`0` unguarded AVX/AVX2/BMI instructions); client builds auto-select `x86-64-v3` on AVX2 CPUs (`ST_CPU_ARCH=v2|v3`).
- **Clean Zero-Config Defaults:** Fresh installs default to `1920x1080` Windowed, `resolution = original`, tear-free `vk_present = fifo`, `upscaler = fsr`, `fg_mode = off`, `reflex = off`, `antilag2 = off`, `xell = off`, `framewarp = 0` (Experimental), `memory = auto`, `fps_limit = 60`, and Celestial Switch 2 F1 menu theme.

### Install & Update

- **From `0.1.0` / `0.2.0` (Recommended):** Open **SkywardLauncher** → **Check Updates** → **Update & Relink v0.3.0** (or extract `SteelTemple-SkywardTears-0.3.0-Update.zip` over your install). Saves, `totk.ini`, dump, and mods are preserved.
- **New Install:** Run `SteelTemple-SkywardTears-0.3.0-Full-Setup-Wizard.exe` (no admin required) or extract `SteelTemple-SkywardTears-0.3.0-Portable-StandAlone.zip`.

---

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
