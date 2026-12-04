"""Visual QA & Style-Bible verification CLI for rendered 9:16 vertical animated shorts."""
from __future__ import annotations

import argparse
import json
import os
import subprocess
import numpy as np
from PIL import Image


def inspect_video(mp4_path: str, out_dir: str | None = None) -> dict:
    """Probe MP4 stream specs and check sample frames for resolution, luma, and ink ratio."""
    probe = subprocess.check_output(
        [
            "ffprobe", "-v", "error", "-show_entries",
            "format=duration,size:stream=codec_name,codec_type,width,height,r_frame_rate,sample_rate",
            "-of", "json", mp4_path,
        ],
        text=True,
    )
    info = json.loads(probe)
    v_stream = next(s for s in info["streams"] if s["codec_type"] == "video")
    a_stream = next((s for s in info["streams"] if s["codec_type"] == "audio"), None)

    assert v_stream["width"] == 1080 and v_stream["height"] == 1920, "Video must be 1080x1920"
    assert a_stream is not None and int(a_stream["sample_rate"]) == 48000, "Audio must be 48000 Hz"

    stats = {"video": v_stream, "audio": a_stream, "format": info["format"], "frames": []}
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        subprocess.run(
            [
                "ffmpeg", "-y", "-i", mp4_path, "-vf",
                "select='not(mod(n,150))'", "-vsync", "0",
                os.path.join(out_dir, "qa_%03d.png"),
            ],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        for fn in sorted(os.listdir(out_dir)):
            if not fn.endswith(".png"):
                continue
            arr = np.asarray(Image.open(os.path.join(out_dir, fn)).convert("RGB"), dtype=np.float32) / 255.0
            luma = 0.2126 * arr[..., 0] + 0.7152 * arr[..., 1] + 0.0722 * arr[..., 2]
            stats["frames"].append({
                "file": fn,
                "mean_luma": round(float(luma.mean()), 3),
                "dark_ink_ratio": round(float((luma < 0.12).mean()), 3),
            })
    return stats


def main() -> None:
    parser = argparse.ArgumentParser(description="Verify rendered 1080x1920 animated short.")
    parser.add_argument("mp4", help="Path to rendered MP4 file")
    parser.add_argument("--qa-dir", default=None, help="Optional temp directory for extracted QA PNGs")
    args = parser.parse_args()
    result = inspect_video(args.mp4, args.qa_dir)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
