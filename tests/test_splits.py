"""Contract tests for chemtox/splits.py :: split

These encode the agreed behaviour. Each test is a stub: the docstring says
what to assert, and the body skips until the function exists. Fill in the
assertions as you implement, and delete the skip.

Run from the project root:  pytest -q

Contract under test:
  * A scaffold split puts every molecule sharing a Bemis-Murcko scaffold on
    one side of the partition. No scaffold in two partitions, ever.
  * Partitions are disjoint and cover every row: no row lost, none duplicated.
  * Deterministic given a seed.
  * frac_valid == 0.0 yields an empty "valid" index, not a missing key.
  * Realized fractions approach the requested ones but will not match exactly,
    because scaffold groups are indivisible.
"""

import pytest

pytestmark = pytest.mark.skip(reason="chemtox.splits not implemented yet")


# A handful of molecules sharing cores, for the fixtures to use once the
# implementation lands. Benzene-based, naphthalene-based, and one acyclic.
SMILES = [
    "c1ccccc1C",       # toluene
    "c1ccccc1CC",      # ethylbenzene        -- same scaffold as toluene
    "c1ccccc1CCC",     # propylbenzene       -- same scaffold
    "c1ccc2ccccc2c1",  # naphthalene
    "c1ccc2ccccc2c1C", # methylnaphthalene   -- same scaffold as naphthalene
    "CCCCO",           # butanol             -- no ring system
]


def test_no_scaffold_spans_partitions():
    """Intersect the scaffold sets of train and test. It must be empty."""
    raise NotImplementedError


def test_partitions_are_disjoint_and_complete():
    """Union of the three index sets equals the frame index; no overlaps."""
    raise NotImplementedError


def test_same_seed_gives_same_partition():
    """Two calls with one seed return identical index sets."""
    raise NotImplementedError


def test_different_seeds_give_different_partitions():
    """Guards against a seed that is accepted and then ignored."""
    raise NotImplementedError


def test_empty_valid_fraction_yields_empty_index_not_missing_key():
    """frac_valid=0.0 -> partition["valid"] exists and has length 0."""
    raise NotImplementedError


def test_acyclic_molecules_group_together():
    """Molecules with no ring system share the sentinel scaffold."""
    raise NotImplementedError


def test_random_split_is_not_silently_substituted_for_scaffold():
    """A scaffold split on analog-rich data must NOT look like a random one.

    The regression guard for the leak this module exists to prevent: with
    toluene/ethylbenzene/propylbenzene present, a scaffold split can never
    place one in train and another in test.
    """
    raise NotImplementedError


def test_does_not_mutate_input_frame():
    """Compare the frame to a copy taken before the call."""
    raise NotImplementedError
