# On-Device Transcription

A very simple script to transcribe `.m4a` audio files locally on macOS Apple Silicon using [mlx-whisper](https://github.com/ml-explore/mlx-examples/tree/main/whisper) and the `whisper-large-v3-mlx` model.

## Example Output

Output contains the time associated with each segment to aid in further summarization by LLMs.


```
✓ Transcribed recording.m4a in 2:04
[0:00] Welcome to the podcast.
[0:03] Today we're going to talk about on-device machine learning.
[1:12] Let's start with the basics.
```

## Prerequisites

- macOS on Apple Silicon
- [FFmpeg](https://ffmpeg.org/) — needed to decode m4a (AAC) audio into raw PCM waveform data for the Whisper model
  ```bash
  brew install ffmpeg
  ```
- [uv](https://docs.astral.sh/uv/getting-started/installation/)

## Usage

```bash
uv run transcribe.py recording.m4a
```

`uv run` will auto-create a virtual environment and install dependencies on first run.

Multiple files can be transcribed in one invocation:

```bash
uv run transcribe.py file1.m4a file2.m4a
```

## Saving Output

The transcript is printed to stdout and a progress spinner is shown on stderr. To save the transcript to a file while watching progress in the terminal:

```bash
uv run transcribe.py recording.m4a > transcript.txt
```

To capture both separately:

```bash
uv run transcribe.py recording.m4a > transcript.txt 2> progress.log
```
