"""Train/test partitioning.

Chemistry hands you no time axis, so unlike a backtest the split is a modeling
choice you have to defend. The default is a scaffold split.

A Bemis-Murcko scaffold is a molecule's ring-system core with side chains
stripped. A scaffold split keeps every molecule sharing a core on one side of
the partition. A random split instead leaves close analogs of each test
compound in training, so the model can interpolate between near-duplicates and
reports a score it will not reproduce on genuinely new chemistry.

Delegate the scaffold logic to RDKit (or DeepChem/TDC). Hand-rolling it is a
classic place to introduce a quiet leak.
"""

from __future__ import annotations

import pandas as pd

from chemtox.config import SplitConfig


def scaffold(smiles: str, include_chirality: bool = False) -> str:
    """Return the Bemis-Murcko scaffold SMILES for one molecule.

    Molecules with no ring system return a well-defined sentinel (the empty
    scaffold) rather than raising; acyclic compounds are common in assay data
    and must all land in the same group.
    """
    raise NotImplementedError


def split(
    frame: pd.DataFrame,
    config: SplitConfig,
    seed: int,
) -> dict[str, pd.Index]:
    """Partition `frame` into index sets keyed "train", "valid", "test".

    Contract:
      * For kind == "scaffold": no scaffold appears in more than one partition.
        This is the property the tests assert, and it is the whole reason the
        module exists.
      * Partitions are disjoint and together cover every row. No row is
        dropped, none is duplicated.
      * Deterministic given `seed`. Same frame, config and seed give the same
        partition.
      * `frac_valid == 0.0` yields an empty "valid" index, not a missing key.
      * Scaffold groups are assigned largest-first so the fractions are
        approached as closely as the group sizes allow; the realized fractions
        will not match the requested ones exactly, and that is expected.
    """
    raise NotImplementedError


def scaffold_report(frame: pd.DataFrame, partition: dict[str, pd.Index]) -> pd.DataFrame:
    """Summarize a partition: rows, unique scaffolds and class balance per side.

    Worth printing on every run. A test set with three scaffolds, or with all
    the actives on one side, explains a surprising score faster than anything
    else.
    """
    raise NotImplementedError
