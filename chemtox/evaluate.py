"""Orchestration: config in, metrics file out.

The only module that knows the order of the pipeline. Everything it calls is
a pure-ish function from another module, which is what makes the stages
independently testable.

Per seed:
    split -> featurize train/test -> fit -> predict -> domain -> score

Then aggregate across seeds and write one metrics file for the run.
"""

from __future__ import annotations

import pandas as pd

from chemtox.config import Config


def run_seed(frame: pd.DataFrame, features, config: Config, seed: int) -> tuple[dict, pd.DataFrame]:
    """Execute one seed's split/fit/predict/score cycle.

    Returns that seed's score mapping and its per-compound prediction table.

    Contract:
      * Nothing fitted here may see test-set rows. The featurizer is
        structure-only so it can be computed once up front, but anything that
        learns from data (scaling, feature selection, imputation) must be fit
        on train alone. This is the cheminformatics form of lookahead bias,
        and it is the single easiest way to produce a number that evaporates.
      * No mutation of `frame` or `features`.
    """
    raise NotImplementedError


def run(config: Config) -> dict:
    """Execute the full experiment across `config.seeds`, write artifacts.

    Writes:
      reports/metrics/<run_name>-<config_hash>.json   committed
      reports/figures/<run_name>-<config_hash>.png    gitignored
      models/<run_name>-<config_hash>-seed<N>.pkl     gitignored

    Contract:
      * Refuses to overwrite an existing metrics file for the same config hash
        unless explicitly told to. Two different results under one name is
        worse than a crash.
      * Records the git SHA and whether the tree was dirty. A score produced
        from uncommitted code should be labelled as such.
    """
    raise NotImplementedError
