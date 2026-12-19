"""Molecules -> numeric feature matrix.

A thin seam over RDKit, not a reimplementation of it. The point of the module
is that the featurizer can be swapped from a config file without the rest of
the pipeline noticing.

Two families:
  * Morgan fingerprints (ECFP): fixed-length bit vectors marking which circular
    substructures are present. The default for toxicity work.
  * Descriptors: computed physicochemical numbers (MW, logP, TPSA, ...).
    Interpretable, cheap, usually weaker alone.
"""

from __future__ import annotations

import numpy as np
import pandas as pd

from chemtox.config import FeaturizerConfig


def featurize(smiles: pd.Series, config: FeaturizerConfig) -> np.ndarray:
    """Return the feature matrix for `smiles`, shape (len(smiles), n_features).

    Contract:
      * Deterministic. Same input and config give a bit-identical matrix, on
        any machine. This is tested; a nondeterministic featurizer makes every
        downstream comparison meaningless.
      * Row order matches input order exactly. No reordering, no dropping. A
        molecule that fails to featurize must surface, not vanish, or features
        and labels silently desynchronize.
      * Expects already-standardized SMILES. Featurizing raw input gives
        different vectors for the same molecule spelled two ways.
    """
    raise NotImplementedError


def feature_names(config: FeaturizerConfig) -> list[str]:
    """Return column names for the matrix `featurize` produces.

    Needed for any feature-importance reporting to be interpretable.
    """
    raise NotImplementedError
