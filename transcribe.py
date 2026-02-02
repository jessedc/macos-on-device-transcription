import sys
import threading
import time

import mlx_whisper

SPINNER = "⠋⠙⠹⠸⠼⠴⠦⠧⠇⠏"


def transcribe_with_progress(file):
    result = None
    error = None

    def run():
        nonlocal result, error
        try:
            result = mlx_whisper.transcribe(
                file,
                path_or_hf_repo="mlx-community/whisper-large-v3-mlx",
                language="en",
                condition_on_previous_text=False,
            )
        except Exception as e:
            error = e

    thread = threading.Thread(target=run)
    thread.start()

    i = 0
    start_time = time.monotonic()
    while thread.is_alive():
        elapsed = time.monotonic() - start_time
        mins, secs = divmod(int(elapsed), 60)
        frame = SPINNER[i % len(SPINNER)]
        print(f"\r{frame} Transcribing {file}... {mins}:{secs:02d}", end="", file=sys.stderr, flush=True)
        i += 1
        thread.join(timeout=0.1)

    elapsed = time.monotonic() - start_time
    mins, secs = divmod(int(elapsed), 60)
    print(f"\r✓ Transcribed {file} in {mins}:{secs:02d}  ", file=sys.stderr)

    if error is not None:
        raise error

    return result


def main():
    if len(sys.argv) < 2:
        print("Usage: uv run transcribe.py <file.m4a> [file2.m4a ...]", file=sys.stderr)
        sys.exit(1)

    for file in sys.argv[1:]:
        result = transcribe_with_progress(file)
        for seg in result["segments"]:
            minutes, seconds = divmod(int(seg["start"]), 60)
            print(f"[{minutes}:{seconds:02d}] {seg['text'].strip()}")


if __name__ == "__main__":
    main()
