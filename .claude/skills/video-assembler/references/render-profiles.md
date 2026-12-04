# HyperFrames Render Profiles on Apple Silicon (8 GB & 16 GB Baselines)

HyperFrames uses headless Chrome and FFmpeg under the hood (`specs/host-profiles.json`, `src/pipeline/hostprofile.py`). Both **8 GB** (`apple-silicon-8gb`) and **16 GB** (`apple-silicon-16gb`) Apple Silicon M2 hosts are supported while keeping compositions portable across both.

---

## 1. Quality Presets

| Quality Preset | CRF / Profile | Target Use | Render Speed (30s–45s composition) | Peak RSS (8 GB `--low-memory-mode` / 16 GB auto) |
|---|---|---|---|---|
| `--quality draft` | CRF 28 / Fast | Rapid iteration, timing checks | ~10 – 20s | Low (<1.2 GB / ~1.7 GB) |
| `--quality looks` | CRF 16 (Default) | Standard development review | ~22 – 27s | Medium (~0.8–1.3 GB / ~1.7–2.85 GB) |
| `--quality delivery` | High bitrate | Final publication / master export | ~40 – 60s | Medium-High (<1.8 GB / <3.2 GB) |

---

## 2. Host-Profile Render Flags (8 GB vs 16 GB)

- `--low-memory-mode` (`apple-silicon-8gb` or `MOTION_LAB_HOST_PROFILE=8gb`):
  **Mandatory on <= 8 GB hosts** (or forced via `MOTION_LAB_HOST_PROFILE=8gb` / `PRODUCER_LOW_MEMORY_MODE=1`). Pins Chrome worker instances to `1` and uses screenshot capture mode (~686 MB on 720p30 landscape, ~1.30 GB on portrait).
- Auto-worker mode (`apple-silicon-16gb`, HyperFrames `0.10.15`):
  Used automatically by `studio.py`, `render-segments.py`, `scene-revise.py`, `bakeoff.py`, `build-project.sh`, and `render.sh` on > 12 GB hosts. Saves ~25% on Three.js 3D renders (`14.90 s` vs `19.93 s` at `2.85 GB` vs `1.56 GB` peak RSS on 10 s 720p30) and ~10% on 45 s portrait (`24.14 s` vs `26.73 s` at `2.41 GB` vs `1.30 GB` peak RSS). Both devices keep jobs serialized behind the single `heavy` host lock (`session-guard.py`).
- `--fps 30`:
  Standard 30 fps produces smooth motion graphics with 50% fewer frames to capture than 60 fps.
- `--format mp4`:
  Standard H.264 MP4 output compatible with all editing tools and web players.

---

## 3. Two-Pass Assembly Strategy

Rather than having Chrome handle audio encoding during capture (which can lead to desynchronization on slow frames):
1. **Pass 1:** Render silent video track via HyperFrames (`renders/visuals.mp4`).
2. **Pass 2:** Multiplex high-fidelity AAC audio from the master WAV via FFmpeg stream copy (`-c:v copy -c:a aac -b:a 192k`).
   - Time elapsed for Pass 2: **< 0.3 seconds**.
   - Guarantee: Perfect, zero-drift synchronization.

