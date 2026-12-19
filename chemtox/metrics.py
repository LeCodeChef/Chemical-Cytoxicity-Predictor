"""Scores and the per-compound prediction table.

Everything here dispatches on `task`. This is the only module whose contents
differ substantially between assay classification and IC50 regression, which
is why the target choice does not need to be settled to build the rest.

  classification: ROC-AUC, PR-AUC, balanced accuracy, MCC, confusion matrix
  regression:     RMSE, MAE, R-squared, Spearman rho

Prefer PR-AUC over ROC-AUC when actives are rare: ROC-AUC flatters a model on
imbalanced data, and toxicity assay data is usually imbalanced.
"""

from __future__ import annotations

from pathlib import Path

import numpy as np
import pandas as pd

from chemtox.config import Config, Task


def score(y_true: np.ndarray, y_pred: np.ndarray, task: Task) -> dict[str, float]:
    """Return the metric set for `task` as a flat name -> value mapping."""
    raise NotImplementedError


def prediction_table(
    frame: pd.DataFrame,
    y_pred: np.ndarray,
    partition: dict[str, pd.Index],
    in_domain: np.ndarray,
) -> pd.DataFrame:
    """One row per compound: smiles, scaffold, split, y_true, y_pred, in_domain.

    This is the analogue of a backtest's trade log, and it is where error
    analysis actually happens. Aggregate scores tell you a model is mediocre;
    this tells you it is mediocre because every false negative is an
    organometallic the featurizer cannot represent.
    """
    raise NotImplementedError


def aggregate(per_seed: list[dict[str, float]]) -> dict[str, dict[str, float]]:
    """Collapse per-seed scores into mean, std, min and max per metric.

    Scaffold-split scores move several points between seeds. A single-seed
    number is not a result, so nothing downstream accepts one.
    """
    raise NotImplementedError


def write_metrics(
    config: Config,
    aggregated: dict[str, dict[str, float]],
    per_seed: list[dict[str, float]],
    path: Path,
) -> None:
    """Write the run's metrics JSON: the committed reproducibility record.

    Must contain, at minimum: the full config, its hash, the git SHA of the
    working tree, whether the tree was dirty, the seeds, per-seed scores, the
    aggregate, row counts per partition, and library versions. A committed
    score with no run metadata cannot be reproduced and is not worth keeping.
    """
    raise NotImplementedError


def plot_performance(table: pd.DataFrame, task: Task, path: Path) -> None:
    """Write the task's diagnostic figure to `path` (under reports/figures/).

    ROC and precision-recall curves for classification, a predicted-vs-observed
    parity plot for regression. Figures are gitignored and regenerable from the
    prediction table.
    """
    raise NotImplementedError
