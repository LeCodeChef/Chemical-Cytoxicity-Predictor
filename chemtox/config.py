"""Frozen configuration objects and the YAML loader.

The whole run is described by one `Config`. It is frozen so that no stage can
quietly mutate a setting mid-run, and it is written verbatim into the run's
metrics file so a committed score can be traced back to what produced it.

See configs/baseline.yaml for the file format.
"""

from __future__ import annotations

from dataclasses import dataclass, field
from pathlib import Path
from typing import Any, Literal

Task = Literal["classification", "regression"]


@dataclass(frozen=True)
class DatasetConfig:
    source: Literal["tox21", "chembl", "local"]
    target_id: str | None
    activity_threshold: float
    censored: Literal["drop", "as_inactive"]
    raw_dir: Path
    processed_path: Path


@dataclass(frozen=True)
class FeaturizerConfig:
    kind: Literal["morgan", "descriptors", "morgan+descriptors"]
    radius: int
    n_bits: int


@dataclass(frozen=True)
class SplitConfig:
    kind: Literal["scaffold", "random", "stratified_scaffold"]
    frac_train: float
    frac_valid: float
    frac_test: float


@dataclass(frozen=True)
class ModelConfig:
    kind: Literal["random_forest", "logistic", "gradient_boosting"]
    params: dict[str, Any] = field(default_factory=dict)


@dataclass(frozen=True)
class DomainConfig:
    kind: Literal["tanimoto_nn", "none"]
    threshold: float


@dataclass(frozen=True)
class OutputConfig:
    metrics_dir: Path
    figures_dir: Path
    models_dir: Path


@dataclass(frozen=True)
class Config:
    run_name: str
    task: Task
    dataset: DatasetConfig
    featurizer: FeaturizerConfig
    split: SplitConfig
    model: ModelConfig
    seeds: tuple[int, ...]
    applicability_domain: DomainConfig
    output: OutputConfig


def load_config(path: str | Path) -> Config:
    """Parse a YAML config file into a frozen `Config`.

    Contract:
      * Unknown keys raise rather than being silently ignored. A typo'd key
        that defaults quietly is how you end up reporting a random split as a
        scaffold split.
      * split.frac_train + frac_valid + frac_test must sum to 1.0.
      * task == "regression" with dataset.censored == "as_inactive" raises:
        imputing a censored ">100 uM" as a real number poisons the regression.
      * Relative paths resolve against the config file's directory.
    """
    raise NotImplementedError


def config_hash(config: Config) -> str:
    """Return a short stable digest of `config`, for naming run artifacts.

    Must be insensitive to key ordering and to whether paths were given as
    `str` or `Path`, so that re-running the same experiment lands on the same
    hash.
    """
    raise NotImplementedError
