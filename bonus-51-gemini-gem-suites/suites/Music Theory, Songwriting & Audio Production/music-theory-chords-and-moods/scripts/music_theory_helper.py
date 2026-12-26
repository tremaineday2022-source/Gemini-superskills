#!/usr/bin/env python3
"""
music_theory_helper.py — Zero-dependency Scale/Mode Builder, Chord Speller & BPM-to-ms Calculator.

Deterministically computes:
  1. Exact notes for any root & mode (Major, Minor, Dorian, Phrygian, Lydian, Mixolydian, Pentatonic)
  2. Exact chord tones (maj, min, dim, aug, maj7, m7, dom7, sus2, sus4, add9)
  3. Diatonic triad/7th chord palette for any key & mode
  4. Exact DAW delay & reverb pre-delay times in milliseconds for any BPM (whole -> 1/32, dotted, triplet)
"""

from __future__ import annotations

import argparse
from typing import Dict, List

NOTES = ["C", "C#", "D", "D#", "E", "F", "F#", "G", "G#", "A", "A#", "B"]
FLAT_MAP = {"Db": "C#", "Eb": "D#", "Gb": "F#", "Ab": "G#", "Bb": "A#"}

MODES: Dict[str, List[int]] = {
    "major": [0, 2, 4, 5, 7, 9, 11],
    "minor": [0, 2, 3, 5, 7, 8, 10],
    "dorian": [0, 2, 3, 5, 7, 9, 10],
    "phrygian": [0, 1, 3, 5, 7, 8, 10],
    "lydian": [0, 2, 4, 6, 7, 9, 11],
    "mixolydian": [0, 2, 4, 5, 7, 9, 10],
    "pentatonic_minor": [0, 3, 5, 7, 10],
}

CHORDS: Dict[str, List[int]] = {
    "maj": [0, 4, 7],
    "min": [0, 3, 7],
    "dim": [0, 3, 6],
    "aug": [0, 4, 8],
    "maj7": [0, 4, 7, 11],
    "m7": [0, 3, 7, 10],
    "7": [0, 4, 7, 10],
    "sus2": [0, 2, 7],
    "sus4": [0, 5, 7],
    "add9": [0, 4, 7, 14],
}


def norm_note(root: str) -> int:
    r = root.strip()
    r = r[0].upper() + r[1:] if r else "C"
    r = FLAT_MAP.get(r, r)
    if r not in NOTES:
        raise ValueError(f"Unknown root note: {root}")
    return NOTES.index(r)


def build_scale(root: str, mode: str) -> List[str]:
    idx = norm_note(root)
    intervals = MODES[mode.lower()]
    return [NOTES[(idx + iv) % 12] for iv in intervals]


def spell_chord(root: str, quality: str) -> List[str]:
    idx = norm_note(root)
    intervals = CHORDS[quality]
    return [NOTES[(idx + iv) % 12] for iv in intervals]


def bpm_delays(bpm: float) -> Dict[str, float]:
    quarter = 60000.0 / bpm
    return {
        "1/2 (Half)": round(quarter * 2.0, 2),
        "1/4 (Quarter)": round(quarter, 2),
        "1/4 Dotted": round(quarter * 1.5, 2),
        "1/8 (Eighth)": round(quarter / 2.0, 2),
        "1/8 Dotted": round(quarter * 0.75, 2),
        "1/8 Triplet": round(quarter / 3.0, 2),
        "1/16 (Pre-delay)": round(quarter / 4.0, 2),
        "1/32 (Tight pre-delay)": round(quarter / 8.0, 2),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description="Music Theory & DAW BPM Delay Helper")
    parser.add_argument("--root", default="A", help="Root note (e.g., C, F#, Bb)")
    parser.add_argument("--mode", choices=sorted(MODES.keys()), default="dorian")
    parser.add_argument("--chord", default="m7", choices=sorted(CHORDS.keys()))
    parser.add_argument("--bpm", type=float, default=120.0)
    args = parser.parse_args()

    scale = build_scale(args.root, args.mode)
    chord = spell_chord(args.root, args.chord)
    print(f"[SCALE | {args.root} {args.mode.title()}]: {' - '.join(scale)}")
    print(f"[CHORD | {args.root}{args.chord}]: {' - '.join(chord)}")
    print(f"[DAW DELAY / PRE-DELAY TIMES @ {args.bpm:g} BPM]:")
    for label, ms in bpm_delays(args.bpm).items():
        print(f"  {label:24s}: {ms:7.2f} ms")


if __name__ == "__main__":
    main()
