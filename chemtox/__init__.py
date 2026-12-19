"""chemtox: chemical cytotoxicity prediction from molecular structure.

Pipeline stages, one module each:

    dataset    fetch assay data, standardize SMILES, write Parquet
    featurize  molecules -> numeric feature matrix
    splits     train/test partitioning (scaffold by default)
    model      estimator construction, fit, predict
    evaluate   orchestration: for each seed, split -> fit -> predict -> score
    metrics    task-dispatched scores and the per-compound prediction table
    domain     applicability domain, i.e. "is this prediction meaningful"
    config     frozen config dataclasses and the YAML loader
    cli        entry point

Nothing here is implemented yet. Each function carries the contract it is
expected to satisfy; the tests in tests/ encode the same contracts.
"""

__version__ = "0.1.0"
