"""Every test says its tier: quick or deep, one of the two.

A test module marks its tier with ``pytestmark = pytest.mark.quick`` (or ``deep``), or each of
its tests marks its own; a test carries one tier, so a test mark inside a marked module is
refused. There is no default: collection stops on a test that carries neither, or both, so no
test drops out of every run. It runs before ``-m`` deselects anything, so it sees every test.
"""

from __future__ import annotations

import pytest

TIERS = ("quick", "deep")


@pytest.hookimpl(tryfirst=True)
def pytest_collection_modifyitems(config: pytest.Config, items: list[pytest.Item]) -> None:
    bad = []
    for item in items:
        tiers = {mark.name for mark in item.iter_markers() if mark.name in TIERS}
        if len(tiers) != 1:
            bad.append(f"{item.nodeid}: {sorted(tiers) or 'no tier'}")
    if bad:
        listed = "\n  ".join(bad)
        raise pytest.UsageError(f"every test is quick or deep, one of the two:\n  {listed}")
