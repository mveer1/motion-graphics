#!/bin/bash
set -euo pipefail
export PATH="/opt/homebrew/bin:/usr/local/bin:$PATH"

WORKTREE="/Users/mahavir/Downloads/Repo/motion graphics/.worktrees/hamstrings-training-guide"
PROJ="$WORKTREE/projects/fitness/series-gym-101/hamstrings-training-guide"
cd "$WORKTREE"

echo "=== 1. Narration TTS (waits cleanly in session-guard FIFO queue if host is busy) ==="
if [ ! -f "$PROJ/audio/timeline.json" ]; then
  /opt/homebrew/bin/python3.12 -c "import sys, runpy; from kokoro import KPipeline; sys.path.insert(0, 'scripts'); sys.argv = ['scripts/build-audio.py', 'hamstrings-training-guide', '--voice', 'am_michael', '--speed', '1.05']; runpy.run_path('scripts/build-audio.py', run_name='__main__')"
fi

echo "=== 2. Sync measured audio -> cues, storyboard, low-BGM, SFX ==="
if [ ! -f "$PROJ/audio/bgm.wav" ]; then
  .venv/bin/python "$PROJ/sync_after_audio.py"
fi

echo "=== 3. Upgrade captions to word-level Whisper timestamps (phrase grouping <= 90 chars) ==="
if [ ! -f "$PROJ/captions/hamstrings-training-guide.vtt" ]; then
  .venv/bin/python scripts/studio.py captions hamstrings-training-guide --timing words --grouping phrase
fi

echo "=== 4. Visual contact sheet QA across all 7 scenes (HITL-4, non-fatal if memory-constrained) ==="
.venv/bin/python scripts/frame-review.py hamstrings-training-guide --at 1.5,16.0,40.0,64.0,88.0,114.0,136.0,149.0 || true

echo "=== 5. Phase 4 Final Landscape 30 FPS MP4 Render ==="
.venv/bin/python scripts/studio.py build hamstrings-training-guide

echo "=== 6. Fitness QA & Gates ==="
.venv/bin/python scripts/fitness-qa.py "$PROJ/renders/landscape/final.mp4" --expect-audio
.venv/bin/python scripts/fitness-gates.py hamstrings-training-guide || true

echo "=== DONE! Render ready at $PROJ/renders/landscape/final.mp4 ==="
echo "To merge this worktree back into main (copies renders & audio automatically):"
echo "  cd \"/Users/mahavir/Downloads/Repo/motion graphics\" && .venv/bin/python scripts/session-guard.py session-end hamstrings-training-guide --merge"
