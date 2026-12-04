"""Broadcast-grade Edge-TTS synthesizer with dynamic rate/pitch modulation and warm FFmpeg EQ."""
from __future__ import annotations

import asyncio
import json
import os
import subprocess
from typing import Any, Dict, List
import edge_tts


def get_audio_duration(path: str) -> float:
    """Return media duration in seconds using ffprobe."""
    out = subprocess.check_output(
        [
            "ffprobe", "-v", "error", "-show_entries", "format=duration",
            "-of", "default=noprint_wrappers=1:nokey=1", path,
        ],
        text=True,
    ).strip()
    return float(out)


async def build_voiceover(
    lines: List[Dict[str, Any]],
    out_dir: str,
    voice: str = "en-US-AndrewNeural",
    fps: int = 30,
) -> Dict[str, Any]:
    """Synthesize per-line modulated speech, tighten pauses, apply broadcast EQ, and write timings.json."""
    chunk_dir = os.path.join(out_dir, "audio_chunks")
    os.makedirs(chunk_dir, exist_ok=True)

    for idx, item in enumerate(lines):
        raw_mp3 = os.path.join(chunk_dir, f"{idx:02d}_{item['id']}_raw.mp3")
        trim_wav = os.path.join(chunk_dir, f"{idx:02d}_{item['id']}.wav")
        if os.path.exists(trim_wav) and os.path.getsize(trim_wav) > 1024:
            continue
        for attempt in range(4):
            try:
                comm = edge_tts.Communicate(
                    item["text"],
                    voice,
                    rate=item.get("rate", "+5%"),
                    pitch=item.get("pitch", "+0Hz"),
                )
                await comm.save(raw_mp3)
                break
            except Exception:
                if attempt == 3:
                    raise
                await asyncio.sleep(1.5 * (attempt + 1))

        subprocess.run(
            [
                "ffmpeg", "-y", "-i", raw_mp3, "-af",
                "silenceremove=start_periods=1:start_silence=0.02:start_threshold=-45dB,"
                "areverse,silenceremove=start_periods=1:start_silence=0.03:start_threshold=-45dB,"
                "areverse,aresample=48000",
                "-ac", "1", trim_wav,
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )

    concat_inputs: List[str] = []
    filter_parts: List[str] = []
    t = 0.16
    timings: List[Dict[str, Any]] = []

    lead_wav = os.path.join(chunk_dir, "lead_silence.wav")
    subprocess.run(
        ["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono", "-t", "0.16", lead_wav],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    concat_inputs.extend(["-i", lead_wav])
    filter_parts.append("[0:a]")
    inp_idx = 1

    for idx, item in enumerate(lines):
        wav_path = os.path.join(chunk_dir, f"{idx:02d}_{item['id']}.wav")
        dur = get_audio_duration(wav_path)
        start_t = round(t, 4)
        end_t = round(t + dur, 4)
        pause = float(item.get("pause_after", 0.14))
        beat_end = round(end_t + pause, 4)

        timings.append({
            "index": idx,
            "id": item["id"],
            "start": start_t if idx > 0 else 0.0,
            "speech_start": start_t,
            "speech_end": end_t,
            "end": beat_end,
            "duration": round(beat_end - (start_t if idx > 0 else 0.0), 4),
            "caption": list(item.get("caption", ("", ""))),
            "highlight": item.get("highlight", ""),
            "impact_after": bool(item.get("impact_after", False)),
        })

        concat_inputs.extend(["-i", wav_path])
        filter_parts.append(f"[{inp_idx}:a]")
        inp_idx += 1

        pause_wav = os.path.join(chunk_dir, f"pause_{idx:02d}.wav")
        subprocess.run(
            ["ffmpeg", "-y", "-f", "lavfi", "-i", "anullsrc=r=48000:cl=mono", "-t", f"{pause:.3f}", pause_wav],
            check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        concat_inputs.extend(["-i", pause_wav])
        filter_parts.append(f"[{inp_idx}:a]")
        inp_idx += 1
        t = beat_end

    raw_voice = os.path.join(out_dir, "voice_raw.wav")
    filter_str = "".join(filter_parts) + f"concat=n={len(filter_parts)}:v=0:a=1[aout]"
    subprocess.run(
        ["ffmpeg", "-y"] + concat_inputs + ["-filter_complex", filter_str, "-map", "[aout]", raw_voice],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

    polished_voice = os.path.join(out_dir, "voice_polished.wav")
    subprocess.run(
        [
            "ffmpeg", "-y", "-i", raw_voice, "-af",
            "highpass=f=85,equalizer=f=210:t=q:w=1.2:g=2.5,"
            "equalizer=f=3200:t=q:w=1.5:g=2.0,"
            "acompressor=threshold=-18dB:ratio=3:attack=10:release=110,aresample=48000",
            polished_voice,
        ],
        check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )

    total_dur = get_audio_duration(polished_voice)
    manifest = {
        "total_duration": round(total_dur, 4),
        "fps": fps,
        "total_frames": int(round(total_dur * fps)),
        "beats": timings,
    }
    with open(os.path.join(out_dir, "timings.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, indent=2, ensure_ascii=False)
    return manifest
