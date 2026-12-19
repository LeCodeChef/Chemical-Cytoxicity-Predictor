"""Estimator construction, fitting and prediction.

Deliberately thin. The estimator is a scikit-learn object, so this module
exists to map a config onto one and to keep the task dispatch
(classification vs regression) in a single place.
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Protocol

import numpy as np

from chemtox.config import ModelConfig, Task


class Estimator(Protocol):
    """The scikit-learn surface the rest of the pipeline relies on."""

    def fit(self, X: np.ndarray, y: np.ndarray) -> Any: ...
    def predict(self, X: np.ndarray) -> np.ndarray: ...


def build(config: ModelConfig, task: Task, seed: int) -> Estimator:
    """Construct an unfitted estimator for `task`.

    Contract:
      * `seed` is threaded into the estimator's own random_state. An estimator
        left unseeded makes the multi-seed evaluation meaningless, since the
        spread then mixes split variance with fit variance.
      * Raises on a model kind that does not support `task`, rather than
        silently substituting one that does.
    """
    raise NotImplementedError


def predict(estimator: Estimator, X: np.ndarray, task: Task) -> np.ndarray:
    """Return predictions for `X`.

    For classification, returns the positive-class probability, not the hard
    label. Thresholding is a reporting decision and belongs in metrics.py,
    where it can be varied without refitting.
    """
    raise NotImplementedError


def save(estimator: Estimator, path: Path) -> None:
    """Serialize a fitted estimator to `path` (under models/, gitignored)."""
    raise NotImplementedError


def load(path: Path) -> Estimator:
    """Load a serialized estimator.

    Note for later: an estimator pickled by one scikit-learn version is not
    reliably loadable by another. Record the version alongside the file.
    """
    raise NotImplementedError
