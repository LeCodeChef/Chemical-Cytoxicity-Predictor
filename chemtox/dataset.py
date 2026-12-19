"""Fetch assay data and standardize it into one Parquet table.

This module is the authoritative record of how `data/` was produced; `data/`
itself is gitignored. Anyone cloning the repo should be able to regenerate the
processed table from here alone.

Output schema (one row per compound, after standardization):

    smiles        str    canonical, desalted, neutralized SMILES
    inchikey      str    standardization-stable identity, used for dedup
    y             float  label: 0/1 for classification, pIC50 for regression
    y_raw         float  the source value before thresholding, if any
    censored      bool   True where the source reported ">" or "<"
    source_id     str    provenance, e.g. the ChEMBL assay or Tox21 column
"""

from __future__ import annotations

from pathlib import Path

import pandas as pd

from chemtox.config import DatasetConfig, Task


def fetch(config: DatasetConfig) -> Path:
    """Download the raw assay data into `config.raw_dir`, return its path.

    Contract:
      * Writes raw bytes untouched. No parsing, no filtering. The point of a
        separate raw stage is that you can re-parse without re-downloading.
      * Idempotent: if the file is already present and complete, do not refetch.
    """
    raise NotImplementedError


def standardize_smiles(smiles: str) -> str | None:
    """Return the canonical form of one SMILES string, or None if unparseable.

    The same molecule has many valid SMILES spellings, so this must run before
    anything that treats a SMILES as an identity. Expected to: parse with
    RDKit, strip salts and solvents to the largest organic fragment, neutralize
    charges, remove explicit hydrogens, canonicalize.

    Contract:
      * Idempotent. standardize(standardize(s)) == standardize(s). This is
        tested, because a non-idempotent standardizer silently breaks dedup
        and scaffold splitting.
      * Returns None rather than raising on invalid input; the caller decides
        whether a parse failure is fatal.
    """
    raise NotImplementedError


def label(
    values: pd.Series,
    censored: pd.Series,
    task: Task,
    config: DatasetConfig,
) -> pd.Series:
    """Turn raw assay values into the `y` column for `task`.

    For regression, `y` is the continuous potency (pIC50 = -log10(IC50 in M)).
    For classification, `y` is 1 where potency exceeds
    `config.activity_threshold`.

    Contract:
      * Censored values ("> 100 uM" means "we stopped measuring", not "100")
        are handled per `config.censored`: dropped, or treated as inactive.
        Never silently coerced to the censoring bound.
      * Unit handling is explicit. Mixing nM and uM is the most common way to
        get a dataset that looks fine and is wrong by three orders of
        magnitude.
    """
    raise NotImplementedError


def build(config: DatasetConfig, task: Task) -> pd.DataFrame:
    """Run fetch -> parse -> standardize -> dedup -> label, write Parquet.

    Contract:
      * Deduplicates on `inchikey`. Where duplicates disagree on label, the
        resolution must be deliberate and recorded, not first-wins.
      * Writes to `config.processed_path` and also returns the frame.
      * Records the row count dropped at each step; silent row loss between
        download and training set is a bug you want to see, not discover.
    """
    raise NotImplementedError


def load(config: DatasetConfig) -> pd.DataFrame:
    """Read the processed Parquet table, building it first if absent."""
    raise NotImplementedError
