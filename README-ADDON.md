# Ai-studio- add-on files

This bundle adds a manually triggered GitHub Actions render job with:
- HyperFrames CLI installed in the runner (Node.js 22)
- Whisper for local speech transcription/subtitles
- FFmpeg for 9:16 MP4 rendering
- Artifact upload so you can retrieve the rendered Short

## Add to your repository
Extract this ZIP and upload/merge its folders into the root of `veer888max/Ai-studio-`.
Do not replace existing project files unless GitHub asks you to resolve a conflict.
This bundle contains `.github/workflows/render-short.yml`, `requirements.txt`, and `scripts/render_short.py`.

## Run
1. Commit a video you own or have permission to use, for example `assets/clips/demo.mp4`.
2. GitHub repo → Actions → **Render Short (HyperFrames + Whisper + FFmpeg)**.
3. Click **Run workflow**; enter the source video path and language.
4. When complete, download the `rendered-short` artifact.

Whisper downloads its `base` model during the run; GitHub-hosted Actions usage may be subject to account quotas/limits. HyperFrames is installed and version-checked in this starter; this first workflow uses FFmpeg for the actual output render. Never repost third-party clips without permission.
