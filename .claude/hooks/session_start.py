#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""Session start - greet user with TTS."""

import subprocess
import sys
from pathlib import Path


def main():
    # Consume stdin (required by hook system)
    sys.stdin.read()

    # Announce greeting
    tts_script = Path(__file__).parent / "utils" / "api_tts.py"
    subprocess.run(
        ["uv", "run", str(tts_script), "Hi _USER_NAME_, let's start coding."],
        capture_output=True,
        timeout=10
    )


if __name__ == "__main__":
    try:
        main()
    except Exception:
        pass
    sys.exit(0)
