import sys

import mlx_whisper


def main():
    if len(sys.argv) < 2:
        print("Usage: uv run transcribe.py <file.m4a> [file2.m4a ...]", file=sys.stderr)
        sys.exit(1)

    for file in sys.argv[1:]:
        result = mlx_whisper.transcribe(
            file, path_or_hf_repo="mlx-community/whisper-large-v3-mlx"
        )
        for seg in result["segments"]:
            minutes, seconds = divmod(int(seg["start"]), 60)
            print(f"[{minutes}:{seconds:02d}] {seg['text'].strip()}")


if __name__ == "__main__":
    main()
