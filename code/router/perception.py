"""Media perception — offline OCR + ASR with a SHA-256-verified cache.

Images: tesseract OCR (text layer of posters/screenshots/circulars).
Voice: faster-whisper transcription (local, no API keys).

Observations are cached in code/router/data/media_observations.json keyed by file
hash so re-runs are deterministic and fast. The cache is a reviewable artifact,
NOT a place for labels — it only stores what the media says.
"""

from __future__ import annotations

import hashlib
import json
import os
import subprocess
import tempfile
from typing import Dict, Optional

CACHE_PATH = os.path.join(os.path.dirname(__file__), "data", "media_observations.json")


def sha256(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _load_cache() -> Dict:
    if os.path.exists(CACHE_PATH):
        with open(CACHE_PATH, encoding="utf-8") as fh:
            return json.load(fh)
    return {}


def _save_cache(cache: Dict) -> None:
    os.makedirs(os.path.dirname(CACHE_PATH), exist_ok=True)
    with open(CACHE_PATH, "w", encoding="utf-8") as fh:
        json.dump(cache, fh, indent=2, ensure_ascii=False)


def _ocr_pass(path: str, psm: str, timeout: int = 60) -> Optional[str]:
    """Single tesseract pass at a given page-segmentation mode."""
    try:
        res = subprocess.run(
            ["tesseract", path, "stdout", "--psm", psm],
            capture_output=True, text=True, timeout=timeout,
        )
        text = (res.stdout or "").strip()
        return text if text else None
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return None


def _ocr_rotated(path: str, timeout: int = 90) -> Optional[str]:
    """180°-flipped pass for upside-down scans/posters (M1/M2 guard)."""
    try:
        import PIL.Image as Image
        import io
        with Image.open(path) as im:
            buf = io.BytesIO()
            im.rotate(180).save(buf, format="PNG")
        tmp = tempfile.NamedTemporaryFile(suffix=".png", delete=False)
        tmp.write(buf.getvalue())
        tmp.close()
        try:
            return _ocr_pass(tmp.name, "6", timeout)
        finally:
            os.unlink(tmp.name)
    except Exception:
        return None


def _ocr_qr(path: str, timeout: int = 20) -> Optional[str]:
    """QR/barcode decode via system zbarimg (P0-4b guard, T8/T9).

    Quishing (QR-phishing) is a fast-growing evasion: text-in-image scams
    hide a malicious URL in a QR code that tesseract can never read. zbarimg
    decodes the payload; if it's a URL it gets fused into media_text and the
    existing SUSPICIOUS_URL / PHISHING_DOMAIN_HINTS matchers catch it.
    """
    try:
        res = subprocess.run(
            ["zbarimg", "--quiet", path],
            capture_output=True, text=True, timeout=timeout,
        )
        out = (res.stdout or "").strip()
        if not out:
            return None
        # zbarimg emits "QR-Code:https://..." lines; take the first payload
        payload = out.splitlines()[0].split(":", 1)[-1].strip()
        return payload if payload else None
    except (FileNotFoundError, subprocess.TimeoutExpired):
        return None


def ocr_image(path: str) -> Optional[str]:
    """Return OCR text for an image, or None if unavailable.

    Multi-pass (M1/M2 guard, failure audit): psm 6 (uniform block) first;
    if empty, psm 11 (sparse text — handles rotated posters, flyers, mixed
    layouts); if still empty, a 180°-rotated pass for upside-down scans.
    QR/barcode payloads are decoded separately and APPENDED (P0-4b) so a
    quishing URL never depends on pixel-text quality. Returns the longest
    non-trivial result. The empty-transcript flag for images-with-no-OCR is
    surfaced downstream (has_media_text=False).
    """
    if not os.path.exists(path):
        return None
    best: Optional[str] = None
    for psm in ("6", "11"):
        t = _ocr_pass(path, psm)
        if t:
            # prefer the richer pass (longer text = more signal)
            if best is None or len(t) > len(best):
                best = t
    if best is None:
        best = _ocr_rotated(path)
    qr = _ocr_qr(path)
    if qr:
        best = (best + "\n" if best else "") + f"QR:{qr}"
    return best


def transcribe_audio(path: str) -> Optional[str]:
    """Transcribe an mp3 with faster-whisper (local). Returns None on failure.

    language=None → whisper auto-detects per-utterance. Hardcoding "en" (S15,
    failure audit) makes Hinglish / Hindi / code-switched audio transcribe to
    garbage. Auto-detect handles mixed-language voice notes correctly and is
    slower by only ~10-20% on short clips.
    """
    if not os.path.exists(path):
        return None
    try:
        from faster_whisper import WhisperModel
        model = WhisperModel("small", device="cpu", compute_type="int8")
        segments, info = model.transcribe(path, language=None, beam_size=5)
        text = " ".join(s.text.strip() for s in segments).strip()
        if not text:
            return None
        # Attach detected language hint for downstream suspicion flags
        text = f"[{getattr(info, 'language', 'unknown')}] {text}"
        return text
    except Exception:
        return None


def observe(media_path: str, kind: str, force: bool = False) -> Dict:
    """Perception with caching. kind in {image, voice}."""
    if not os.path.exists(media_path):
        return {"path": media_path, "error": "missing"}
    h = sha256(media_path)
    cache = _load_cache()
    if not force and h in cache:
        return cache[h]

    if kind == "image":
        text = ocr_image(media_path)
        obs = {"path": media_path, "sha256": h, "kind": kind, "ocr": text}
    elif kind == "voice":
        text = transcribe_audio(media_path)
        obs = {"path": media_path, "sha256": h, "kind": kind, "transcript": text}
    else:
        obs = {"path": media_path, "sha256": h, "kind": kind, "text": None}

    cache[h] = obs
    _save_cache(cache)
    return obs


def build_media_index(dataset_root: str) -> Dict:
    """One-shot: observe every image and voice note in the dataset."""
    index: Dict[str, Dict] = {}
    imgs_csv = os.path.join(dataset_root, "images.csv")
    voices_csv = os.path.join(dataset_root, "voice_notes.csv")

    import csv
    if os.path.exists(imgs_csv):
        with open(imgs_csv, newline="", encoding="utf-8-sig") as fh:
            for r in csv.DictReader(fh):
                p = os.path.join(dataset_root, r["file_path"])
                index[r["image_id"]] = observe(p, "image")
    if os.path.exists(voices_csv):
        with open(voices_csv, newline="", encoding="utf-8-sig") as fh:
            for r in csv.DictReader(fh):
                p = os.path.join(dataset_root, r["file_path"])
                index[r["voice_note_id"]] = observe(p, "voice")
    return index


if __name__ == "__main__":
    import sys
    root = sys.argv[1] if len(sys.argv) > 1 else "dataset"
    idx = build_media_index(root)
    n_ocr = sum(1 for v in idx.values() if v.get("ocr"))
    n_tr = sum(1 for v in idx.values() if v.get("transcript"))
    print(f"observed {len(idx)} media files: {n_ocr} OCR'd, {n_tr} transcribed")
    for k, v in idx.items():
        txt = v.get("ocr") or v.get("transcript") or ""
        print(f"  {k}: {txt[:80]!r}")
