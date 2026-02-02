# On-Device Transcription

Transcribe `.m4a` audio files locally on macOS Apple Silicon using [mlx-whisper](https://github.com/ml-explore/mlx-examples/tree/main/whisper) and the `whisper-large-v3-mlx` model.

## Prerequisites

- macOS on Apple Silicon
- [FFmpeg](https://ffmpeg.org/) — needed to decode m4a (AAC) audio into raw PCM waveform data for the Whisper model
  ```bash
  brew install ffmpeg
  ```
- [uv](https://docs.astral.sh/uv/)

## Usage

```bash
uv run transcribe.py recording.m4a
```

`uv run` will auto-create a virtual environment and install dependencies on first run.

Multiple files can be transcribed in one invocation:

```bash
uv run transcribe.py file1.m4a file2.m4a
```

## Example Output

```
[0:00] Welcome to the podcast.
[0:03] Today we're going to talk about on-device machine learning.
[1:12] Let's start with the basics.
```
