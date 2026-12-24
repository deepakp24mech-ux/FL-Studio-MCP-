# BENZEE AI MUSIC PRODUCER — MASTER PRO UNIFIED

A single integrated distribution combining the user-uploaded FL Studio MCP GitHub project with BENZEE music-production engines. It is delivered as **one ZIP, one repository folder, one Python environment, one MCP server process and one MCP client entry**.
![image alt](https://github.com/deepakp24mech-ux/FL-Studio-MCP-/blob/0c48c7af0b846d682cc87df0b903d101c03d858d/Benzee%20AI%20Music%20Producer%20Studio.png)

## Included capabilities

- Original FL Studio MCP control implementation and its upstream MIT license.
- 96 original core FL Studio tools plus 3 upstream BENZEE integration tools.
- 29 BENZEE production tools registered into the same FastMCP instance.
- 128 unique declared MCP tools in total, with no duplicate names.
- Prompt-driven composition, music theory, genre profiles, arrangement blueprints and multitrack MIDI.
- Audio analysis, optional Demucs stem separation, optional Basic Pitch/CREPE ensemble and Demucs stem-wise transcription and remix prototyping.
- Instrument and preset discovery, mixing plans, audio QA and offline EBU R128 mastering.
- Original FL Studio controller scripts, upstream tests, docs, examples and setup resources.
- One unified launcher: `run_benzee_unified.py`.

## Install once on Windows

Install Python 3.12 x64 side-by-side with any other Python versions, then run in PowerShell from this folder. Python 3.12 is selected because the complete upstream MIDI bridge depends on `python-rtmidi`; this installer does not replace or modify your Python 3.14 installation:

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\first_run.ps1
```

This creates one `.venv`, installs the combined dependencies and generates `mcp_config.generated.json` with one MCP server entry. Add that single `benzee-master-pro` entry to Antigravity. The installer does not edit your existing Antigravity/OpenAI configuration.

Run verification:

```powershell
powershell -ExecutionPolicy Bypass -File .\scripts\verify_install.ps1
```

Optional local dashboard:

```powershell
.\.venv\Scripts\python.exe -m uvicorn ui.app:app --host 127.0.0.1 --port 8000
```

Open `http://127.0.0.1:8000`. Keep the dashboard bound to localhost unless you add authentication and deployment hardening.

## Optional audio models

Stem separation requires compatible PyTorch and Demucs. Install with `scripts/install_models.ps1` or the documented audio-model requirements. Polyphonic transcription can use Basic Pitch via `requirements-transcription.txt`. These are optional and can require substantial disk, RAM, VRAM and download time.

Ollama-based local prompt interpretation is optional. Without a configured local model, BENZEE uses its deterministic parser.

## FL Studio integration boundaries

The upstream MCP controls the operations exposed by FL Studio's controller and scripting API, including transport, project state, Piano Roll workflows, existing plugin parameters, Mixer controls, routing, patterns, markers, MIDI export, undo and diagnostics. Windows GUI adapters now support opt-in Plugin Picker loading, native multitrack MIDI import, selected-channel routing, existing Mixer insert layout setup and calibrated native rendering. They require Windows, pyautogui/pywin32/psutil, a visible FL Studio session and a calibrated GUI profile. Plugin loading and MIDI import still require readback/screenshots because FL Studio dialogs vary. The offline mastering engine processes an existing audio render; native rendering is a separate calibrated GUI step. The capability matrix reports these distinctions rather than claiming unsupported operations succeeded.

## Verification status

The unified package's 47 local tests pass in the build environment; Python compilation, static tool-name uniqueness and the one-entry MCP configuration checks pass. The Windows installer reuses a valid Python 3.12 environment and refuses to overwrite an incompatible existing `.venv`. The FastMCP runtime and live FL Studio GUI were not available in this build environment, so perform the Windows verification after installation.

See `docs/ADVANCED_FL_STUDIO_AUTOMATION.md`, `docs/UNIFIED_SINGLE_SERVER.md`, `docs/MASTER_PRO_CONTROL_STACK.md`, `docs/LIMITATIONS.md` and `docs/INSTALLATION.md`. Upstream attribution and license are preserved in `NOTICE_UPSTREAM.md` and `LICENSE`.


## Automatic mixing stage

BENZEE now includes an executable offline multistem mixer (`benzee_mix_audio_stems`). It applies role-aware high/low-pass filtering, track gain, pan, optional compression, stereo summing, premaster headroom and FFprobe verification. The full-song pipeline always creates a mix-session manifest and automatically executes mixing plus mastering when rendered audio stems are supplied. For prompt-generated MIDI, actual audio stems must first be rendered by FL Studio or a supported synthesizer; the system does not mislabel MIDI as a completed audio mix.


## Advanced FL Studio automation

The package includes opt-in Windows GUI automation for Plugin Picker search/selection with live plugin readback, native multitrack MIDI import with Playlist/Channel Rack polling, sequential Channel Rack-to-Mixer routing with full before/after verification, and Mixer insert naming/level/pan writes with live readback. Native rendering also uses a calibrated Render dialog. Run `scripts/calibrate_fl_gui.ps1` once after installation and read `docs/ADVANCED_FL_STUDIO_AUTOMATION.md`. GUI actions require explicit confirmation flags and save screenshots; the full workflow stops when a critical action cannot be verified.

### Reliability hardening

The current build includes atomic production checkpoints, bounded retries for retry-safe tasks, SHA-256 verified FLP backups, ambiguity-safe installed-plugin name resolution, and deterministic Playlist placement manifests. GUI mutations are deliberately not blindly retried: inspect FL Studio after uncertain outcomes to avoid duplicate plugins, clips, or renders. See `docs/ADVANCED_FL_STUDIO_AUTOMATION.md` and `docs/LIMITATIONS.md`.
