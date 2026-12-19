"""Contract tests for chemtox/featurize.py :: featurize

Stubs; see tests/test_splits.py for the convention.

Contract under test:
  * Deterministic. Same SMILES and same config give a bit-identical matrix,
    across calls and across machines.
  * Row order and row count match the input exactly. A molecule that fails to
    featurize surfaces as an error or an explicit all-NaN row; it never
    silently disappears, because that desynchronizes features from labels.
  * Shape follows the config: n_bits columns for morgan.
  * Standardized input is assumed. Two spellings of one molecule, both
    standardized first, give identical rows.
"""

import pytest

pytestmark = pytest.mark.skip(reason="chemtox.featurize not implemented yet")


def test_is_deterministic_across_calls():
    """Two calls on the same input give an array-equal matrix."""
    raise NotImplementedError


def test_output_shape_matches_config():
    """morgan with n_bits=2048 gives (n_molecules, 2048)."""
    raise NotImplementedError


def test_row_order_is_preserved():
    """Featurizing a permuted input gives the correspondingly permuted rows."""
    raise NotImplementedError


def test_row_count_is_preserved():
    """len(output) == len(input), even where a molecule fails to parse."""
    raise NotImplementedError


def test_unparseable_smiles_surfaces_rather_than_vanishing():
    """An invalid SMILES raises or yields a flagged row. It is never dropped."""
    raise NotImplementedError


def test_equivalent_spellings_give_identical_features():
    """Two valid SMILES for one molecule, standardized, featurize identically.

    e.g. "C1=CC=CC=C1" and "c1ccccc1" are both benzene.
    """
    raise NotImplementedError


def test_radius_changes_the_representation():
    """Guards against a config value that is accepted and then ignored."""
    raise NotImplementedError


def test_does_not_mutate_input_series():
    raise NotImplementedError
