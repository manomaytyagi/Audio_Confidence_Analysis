"""Audio recording storage operations."""

import re
import shutil
from pathlib import Path


PROJECT_ROOT = Path(__file__).resolve().parents[3]
RAW_DATA_DIR = PROJECT_ROOT / "data" / "raw"


def save_calibration_recordings(
    participant_id: str,
    reading_path: str,
    natural_path: str
):
    if not re.fullmatch(r"P-[0-9a-fA-F]{32}", participant_id):
        raise ValueError("Invalid participant ID.")

    reading_file = Path(reading_path)
    natural_file = Path(natural_path)

    if not reading_file.is_file():
        raise FileNotFoundError("Reading audio file not found.")

    if not natural_file.is_file():
        raise FileNotFoundError("Natural speech audio file not found.")

    if reading_file.suffix.lower() != ".wav":
        raise ValueError("Reading recording must be a WAV file.")

    if natural_file.suffix.lower() != ".wav":
        raise ValueError("Natural speech recording must be a WAV file.")

    participant_dir = RAW_DATA_DIR / participant_id
    participant_dir.mkdir(parents=True, exist_ok=True)

    session_number = 1

    while True:
        session_id = f"session_{session_number:03d}"
        session_dir = participant_dir / session_id

        try:
            session_dir.mkdir(exist_ok=False)
            break
        except FileExistsError:
            session_number += 1

    reading_destination = session_dir / "baseline_reading.wav"
    natural_destination = session_dir / "baseline_natural.wav"

    try:
        shutil.copy2(reading_file, reading_destination)
        shutil.copy2(natural_file, natural_destination)

    except Exception:
        shutil.rmtree(session_dir, ignore_errors=True)
        raise

    return {
        "session_id": session_id,
        "reading_path": str(reading_destination),
        "natural_path": str(natural_destination)
    }