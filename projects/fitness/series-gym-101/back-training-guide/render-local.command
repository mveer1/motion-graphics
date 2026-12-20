#!/bin/bash
set -euo pipefail

REPO_DIR="/Users/mahavir/Downloads/Repo/motion graphics"
cd "$REPO_DIR"

echo "==> 1/3 Generating HITL-4 contact sheet..."
.venv/bin/python scripts/frame-review.py back-training-guide --at 1.5,16.0,42.0,64.0,90.0,114.0,138.0,152.0

echo "==> 2/3 Rendering final landscape MP4..."
.venv/bin/python scripts/studio.py build back-training-guide

echo "==> 3/3 Running final render QA..."
.venv/bin/python scripts/fitness-qa.py projects/fitness/series-gym-101/back-training-guide/renders/landscape/final.mp4 --expect-audio

echo ""
echo "All done!"
echo "Contact sheet: $REPO_DIR/projects/fitness/series-gym-101/back-training-guide/qa/frame-review/contact-landscape.png"
echo "Final MP4:     $REPO_DIR/projects/fitness/series-gym-101/back-training-guide/renders/landscape/final.mp4"
