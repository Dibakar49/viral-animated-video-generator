"""Musical BGM synthesis, filtered cinematic SFX, and sidechain speech-ducked master mixer."""
from __future__ import annotations

import subprocess
import numpy as np
from scipy import signal

SR = 48000


def butter_lowpass(data: np.ndarray, cutoff: float, fs: int = SR, order: int = 4) -> np.ndarray:
    """Apply zero-phase Butterworth lowpass filter."""
    sos = signal.butter(order, cutoff, btype="low", fs=fs, output="sos")
    return signal.sosfiltfilt(sos, data)


def butter_bandpass(data: np.ndarray, low: float, high: float, fs: int = SR, order: int = 3) -> np.ndarray:
    """Apply zero-phase Butterworth bandpass filter."""
    sos = signal.butter(order, [low, high], btype="band", fs=fs, output="sos")
    return signal.sosfiltfilt(sos, data)


def read_wav_mono(path: str) -> np.ndarray:
    """Load mono float32 waveform at 48 kHz via FFmpeg."""
    raw = subprocess.check_output(
        ["ffmpeg", "-v", "error", "-i", path, "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"]
    )
    return np.frombuffer(raw, dtype=np.float32).copy()


def write_wav_stereo(path: str, stereo: np.ndarray) -> None:
    """Normalize safely and write 48 kHz stereo PCM WAV via FFmpeg."""
    peak = float(np.max(np.abs(stereo)))
    if peak > 0.96:
        stereo = stereo * (0.94 / peak)
    pcm = np.clip(stereo, -1.0, 1.0).astype(np.float32)
    proc = subprocess.Popen(
        ["ffmpeg", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-c:a", "pcm_s16le", path],
        stdin=subprocess.PIPE, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
    )
    proc.communicate(pcm.tobytes())
    if proc.returncode != 0:
        raise RuntimeError("FFmpeg stereo WAV write failed")


def synth_warm_pad(t_arr: np.ndarray, freqs: list[float], amp: float = 0.17) -> np.ndarray:
    """Synthesize detuned warm chord pad filtered cleanly below 1.15 kHz."""
    out = np.zeros_like(t_arr)
    for f in freqs:
        out += 0.45 * np.sin(2 * np.pi * f * t_arr)
        out += 0.25 * np.sin(2 * np.pi * (f * 1.004) * t_arr + 0.4)
        out += 0.25 * np.sin(2 * np.pi * (f * 0.996) * t_arr + 1.0)
    return butter_lowpass(out, 1150.0, order=4) * (amp / max(1, len(freqs)))


def add_filtered_whoosh(l_buf: np.ndarray, r_buf: np.ndarray, t_center: float, dur: float = 0.25, amp: float = 0.24, pan: float = 0.0) -> None:
    """Add smooth bandpass-filtered air whoosh transition SFX."""
    i0 = max(0, int((t_center - dur * 0.5) * SR))
    i1 = min(len(l_buf), i0 + int(dur * SR))
    if i1 <= i0:
        return
    rng = np.random.default_rng(int(t_center * 1000) + 17)
    bp = butter_bandpass(rng.normal(0, 1, i1 - i0), 340.0, 2400.0, order=3)
    env = np.sin(np.linspace(0, np.pi, i1 - i0)) ** 1.5
    sfx = bp * env * (amp / (np.max(np.abs(bp)) + 1e-6))
    l_buf[i0:i1] += sfx * (0.5 - 0.3 * pan)
    r_buf[i0:i1] += sfx * (0.5 + 0.3 * pan)


def add_sub_impact(l_buf: np.ndarray, r_buf: np.ndarray, t_hit: float, amp: float = 0.46) -> None:
    """Add punchy sub-bass drop + filtered snap for B&W impact cuts."""
    i0 = max(0, int(t_hit * SR))
    i1 = min(len(l_buf), i0 + int(0.42 * SR))
    if i1 <= i0:
        return
    t = np.arange(i1 - i0) / SR
    freq = 152.0 * np.exp(-t / 0.036) + 40.0
    sub = np.sin(2 * np.pi * np.cumsum(freq) / SR) * np.exp(-t / 0.13)
    rng = np.random.default_rng(int(t_hit * 1000) + 31)
    snap = butter_bandpass(rng.normal(0, 1, len(t)), 420.0, 2900.0, order=2) * np.exp(-t / 0.04)
    sfx = (0.72 * sub + 0.36 * snap) * amp
    l_buf[i0:i1] += sfx
    r_buf[i0:i1] += sfx


def sidechain_duck_envelope(voice: np.ndarray, floor: float = 0.28) -> np.ndarray:
    """Compute smooth sidechain speech-ducking envelope for BGM."""
    win = int(0.18 * SR)
    rms = np.sqrt(np.convolve(voice ** 2, np.ones(win) / win, mode="same") + 1e-8)
    duck = 1.0 - (1.0 - floor) * np.clip((rms - 0.015) / 0.08, 0.0, 1.0)
    return np.clip(butter_lowpass(duck, 12.0, order=2), floor, 1.0)
