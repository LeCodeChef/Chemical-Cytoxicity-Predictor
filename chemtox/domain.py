"""Applicability domain: is a given prediction meaningful at all?

This has no analogue in a trading backtest and is the part most toxicity
repos skip. A fitted model returns a confident number for any molecule you
hand it, including ones unlike anything it was trained on. The applicability
domain is the check that decides whether that number should be believed.

The default is nearest-neighbour Tanimoto similarity: a test compound is in
domain if its similarity to the closest training compound clears a threshold.
Tanimoto similarity on fingerprints is the shared-bit fraction, 0 to 1; around
0.3-0.4 is the conventional "structurally related" line, though it depends on
the fingerprint and is worth calibrating rather than inheriting.
"""

from __future__ import annotations

import numpy as np

from chemtox.config import DomainConfig


def fit(X_train: np.ndarray, config: DomainConfig) -> object:
    """Build whatever reference structure the domain check needs.

    For tanimoto_nn this is the training fingerprint set, possibly indexed for
    faster neighbour lookup.
    """
    raise NotImplementedError


def similarity_to_training(reference: object, X: np.ndarray) -> np.ndarray:
    """Return each row's similarity to its nearest training compound."""
    raise NotImplementedError


def in_domain(reference: object, X: np.ndarray, config: DomainConfig) -> np.ndarray:
    """Boolean mask: which rows of `X` are inside the applicability domain.

    Contract:
      * Never filters or reorders rows. It annotates. The decision to exclude
        out-of-domain compounds from a headline metric belongs to the caller,
        and should be reported both ways: a model that scores well only on the
        in-domain subset has a narrower claim than its headline suggests.
    """
    raise NotImplementedError
