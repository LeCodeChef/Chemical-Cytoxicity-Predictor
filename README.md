# Chemical Cytotoxicity Predictor
AUTHOR: BEN SU

Predicting chemical cytotoxicity from molecular structure.

> **Status: scaffold only.** Every module carries its intended signature and
> the contract it has to satisfy. Nothing is implemented yet, and the tests are
> skipped stubs. The sections marked TODO are decisions still open.

## How to Use
1. Clone the repo: `git clone https://github.com/LeCodeChef/Chemical-Cytoxicity-Predictor.git`
2. Install in editable mode: `pip install -e ".[dev]"`
3. Copy `.env_example` to `.env` if your data source needs a key.
4. Build the dataset: `chemtox data configs/baseline.yaml`
5. Run an experiment: `chemtox run configs/baseline.yaml`
6. Read the result in `reports/metrics/`.

RDKit is conda-first. The pip wheel generally works on Linux and macOS; if it
gives you trouble, `conda install -c conda-forge rdkit` and install this
package with `--no-deps`.

## Hypothesis
TODO. State what you are predicting and why structure should predict it.

The prediction target is not yet fixed. The layout does not commit to one:
`task: classification | regression` in the config selects between

- **Assay classification** — active/inactive against a threshold, e.g. a Tox21
  assay. Forces you to pick an activity cutoff, which is an arbitrary call you
  should state and justify.
- **IC50 regression** — a continuous potency, in pIC50 units, against a cell
  line from ChEMBL. Forces you to handle censored measurements, where
  `> 100 uM` means "inactive, we stopped measuring" and not `100`.

Only `metrics.py`, the estimator in `model.py`, and the diagnostic plot differ
between the two.

## Data Sources and Pipeline
TODO once the source is fixed. `chemtox/dataset.py` is the authoritative
record of how `data/` was produced; `data/` itself is gitignored, so anyone
cloning this repo regenerates it from the code rather than from committed
bytes.

Standardization runs before anything else: parse, strip salts and solvents to
the largest organic fragment, neutralize charges, canonicalize, then
deduplicate on InChIKey. The same molecule has many valid SMILES spellings,
and skipping this step quietly breaks both deduplication and the scaffold
split.

## Research
TODO. `notebooks/` holds the exploratory work: label balance, descriptor
correlations, which featurizer wins.

## Model Execution
**Featurization (`featurize.py`)**
Morgan fingerprints (ECFP) by default: fixed-length bit vectors marking which
circular substructures are present. Physicochemical descriptors as the
alternative or the complement.

**Splitting (`splits.py`)**
Scaffold split by default. A Bemis-Murcko scaffold is a molecule's ring-system
core with side chains stripped; the split keeps every molecule sharing a core
on one side. A random split leaves close analogs of each test compound in
training, so the model interpolates between near-duplicates and reports a
score it will not reproduce on new chemistry. This is the direct analogue of
an out-of-sample date cut in a backtest, except that chemistry gives you no
time axis, so the split is a choice you have to defend.

**Evaluation (`evaluate.py`)**
Every experiment runs across several seeds. Scaffold-split scores move several
points between seeds, so one number from one seed is not a result; the metrics
file records mean and spread.

**Applicability domain (`domain.py`)**
A fitted model returns a confident number for any molecule, including ones
unlike anything it was trained on. The applicability domain annotates each
prediction with whether it should be believed, by nearest-neighbour Tanimoto
similarity to the training set. Predictions are annotated, never filtered;
report in-domain and overall performance both.

## Layout
```
chemtox/        the package: one module per pipeline stage
configs/        one YAML per experiment; the only record of what was run
data/           gitignored, bytes only, regenerable from dataset.py
notebooks/      exploratory work
reports/
  metrics/      committed JSON: config, git SHA, seeds, scores
  figures/      gitignored, regenerable from the metrics
models/         gitignored, serialized estimators
tests/          contract tests for the stages that can leak
```

What gets committed is the metrics JSON, carrying the full config, its hash,
the git SHA, and whether the tree was dirty. Plots and model files are
regenerable and stay out of git history.

## Results
TODO.

## Sources of Error, Room for Improvement
TODO. Things to be honest about when you get there: the activity threshold or
the censoring rule, the realized scaffold-split fractions, class imbalance
(prefer PR-AUC to ROC-AUC when actives are rare), and how much of the test set
falls outside the applicability domain.
