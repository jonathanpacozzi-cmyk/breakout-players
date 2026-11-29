"""All the functions of the project, shared by the notebooks.

Notebooks load them with:
    from src.functions import *

Rule to respect everywhere: a feature for the prediction at 1 July of year t may only use
information dated BEFORE that date (otherwise: data leakage).

Declare any AI help in LOG_OUTILS.md.
"""

from src import config


# =============================================================================
# 1. Building the player-season table (used in 03_build_panel)
# =============================================================================

def assign_season(date):
    """Map a match date to a season label (e.g. 2023-09-02 -> 2023, season 2023/24, starting 1 July)."""
    raise NotImplementedError


def build_player_season_table(appearances, valuations, players, competitions, clubs):
    """One row per player and season, with features known at 1 July and the target."""
    raise NotImplementedError


def add_target(table):
    """Add the breakout label using the thresholds in config.py
    (config.GROWTH_FACTOR and config.MIN_NEXT_VALUE)."""
    raise NotImplementedError


# =============================================================================
# 2. Split, baseline and evaluation (used in 04_baseline, 05_models, 06_results)
# =============================================================================

def temporal_split(table):
    """Split by season (train on earlier seasons, validate and test on later ones), never at random."""
    raise NotImplementedError


def baseline_rule(table):
    """Simple rule of thumb, e.g. 'young player whose playing time is increasing'."""
    raise NotImplementedError


def evaluate(y_true, y_pred):
    """Metrics suited to rare positives (see the course: confusion matrix, precision, recall, F1)."""
    raise NotImplementedError
