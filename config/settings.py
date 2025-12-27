import os
from pathlib import Path

# Base Project Path
BASE_DIR = Path(__file__).resolve().parent.parent

# Data Paths
DATA_DIR = BASE_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"

# Filenames
FILES = {
    "activity": "dailyActivity_merged.csv",
    "sleep": "sleepDay_merged.csv",
    "hourly_steps": "hourlySteps_merged.csv"
}

# Analysis Settings
RANDOM_SEED = 42

# --- THESE WERE MISSING BEFORE ---
MIN_SLEEP_DURATION = 60      # Minimum minutes to count as a real sleep (not a nap)
MAX_STEPS_THRESHOLD = 50000  # Cap steps at 50k to remove errors