"""Contract tests for chemtox/dataset.py :: standardize_smiles, label, build

Stubs; see tests/test_splits.py for the convention.

Contract under test:
  * standardize_smiles is idempotent: f(f(s)) == f(s). A non-idempotent
    standardizer silently breaks deduplication and scaffold grouping.
  * It returns None on unparseable input rather than raising.
  * Salts and solvents are stripped to the largest organic fragment, so the
    hydrochloride and the free base of one compound collapse to one identity.
  * Censored values are never coerced to their bound. ">100 uM" is not 100.
  * Deduplication is on InChIKey, and label conflicts between duplicates are
    resolved deliberately, not first-wins.
"""

import pytest

pytestmark = pytest.mark.skip(reason="chemtox.dataset not implemented yet")


def test_standardization_is_idempotent():
    """standardize(standardize(s)) == standardize(s) for every fixture."""
    raise NotImplementedError


def test_unparseable_smiles_returns_none():
    """Invalid input returns None; the caller decides if that is fatal."""
    raise NotImplementedError


def test_salt_is_stripped_to_parent():
    """A hydrochloride and its free base standardize to the same string."""
    raise NotImplementedError


def test_charges_are_neutralized():
    """A carboxylate and its acid standardize to the same string."""
    raise NotImplementedError


def test_censored_values_are_not_coerced_to_their_bound():
    """With censored="drop", a ">100 uM" row is absent, not present as 100."""
    raise NotImplementedError


def test_censored_as_inactive_is_rejected_for_regression():
    """load_config raises on task=regression with censored=as_inactive."""
    raise NotImplementedError


def test_duplicates_are_collapsed_on_inchikey():
    """Two spellings of one compound yield one row."""
    raise NotImplementedError


def test_conflicting_duplicate_labels_are_resolved_not_dropped_silently():
    """Duplicates disagreeing on activity resolve per a stated rule."""
    raise NotImplementedError


def test_classification_threshold_is_applied_in_the_stated_units():
    """activity_threshold=5.0 in pIC50 means IC50 = 10 uM, not 5 of anything."""
    raise NotImplementedError
