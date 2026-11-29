"""Shared paths and constants. Every notebook imports from here, so a threshold is changed in one place only."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA_RAW = ROOT / "data" / "raw"
DATA_PROCESSED = ROOT / "data" / "processed"
FIGURES = ROOT / "figures"
TABLES = ROOT / "tables"

# --- Definition of a "breakout" ---
# A player-season is a breakout if, one season later, the market value
# has at least doubled AND reaches at least 5 million euros.
# No minimum starting value: players who come "from nowhere" are kept on purpose.
REFERENCE_DATE = (7, 1)          # (month, day): last valuation known before 1 July each year
GROWTH_FACTOR = 2.0              # next value >= GROWTH_FACTOR * current value...
MIN_NEXT_VALUE = 5_000_000       # EUR: ...and next value >= MIN_NEXT_VALUE

# --- Temporal split (PROVISIONAL: depends on the seasons available once the panel is built) ---
TRAIN_LAST_SEASON = None
VALIDATION_SEASONS = None
TEST_SEASON = None

RANDOM_STATE = 42
