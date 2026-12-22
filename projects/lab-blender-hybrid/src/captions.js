// Placeholder written by `studio.py new`. `studio.py captions <slug> --timing words` replaces it with the cues
// once the narration is timed. Preset: specs/caption-presets.json, guide: docs/caption-design.md.
window.STUDIO_CAPTION_PRESET = {
  "id": "clean-plate",
  "format": "portrait",
  "enter": "fade",
  "roles": {
    "hook": {
      "lane": "mid",
      "scale": 1.15
    },
    "body": {
      "lane": "lower",
      "scale": 1
    },
    "outro": {
      "lane": "lower",
      "scale": 1
    }
  }
};
window.STUDIO_CAPTIONS = [];
