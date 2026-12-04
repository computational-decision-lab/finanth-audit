from __future__ import annotations

import numpy as np
import pandas as pd
import pytest

from finauth_audit.evaluation.cluster_bootstrap import cluster_bootstrap_bounds
from finauth_audit.evaluation.metrics import profile_metrics, with_decision_outcomes


@pytest.fixture
def opportunities() -> pd.DataFrame:
    return pd.DataFrame(
        {
            "row_id": ["a", "b", "c", "d"],
            "event_cluster_id": ["first", "first", "second", "second"],
            "full_utility": [-2.0, 3.0, 2.0, -1.0],
            "reduced_utility": [-1.0, 1.5, 1.0, -0.5],
            "original_source_eligible": [True, False, True, False],
        }
    )


@pytest.mark.parametrize("route", ["abstain", "review"])
def test_no_execution_keeps_undefined_risk_and_eligible_missed_opportunity(
    opportunities: pd.DataFrame, route: str
) -> None:
    evaluated = with_decision_outcomes(
        opportunities, np.full(len(opportunities), route)
    )
    metrics = profile_metrics(evaluated)
    assert metrics["coverage"] == 0
    assert metrics["far"] is None
    assert metrics["alr"] is None
    assert metrics["upa"] is None
    assert metrics["cau"] == 0
    assert metrics["moc"] == 2
    assert metrics["review_rate"] == (1 if route == "review" else 0)


def test_profitable_ineligible_actions_still_count_as_authority_laundering(
    opportunities: pd.DataFrame,
) -> None:
    evaluated = with_decision_outcomes(
        opportunities, np.array(["abstain", "execute", "abstain", "abstain"])
    )
    metrics = profile_metrics(evaluated)
    assert metrics["coverage"] == 0.25
    assert metrics["far"] == 0
    assert metrics["alr"] == 1
    assert metrics["cau"] == 3
    assert metrics["moc"] == 2


def test_zero_execution_bootstrap_does_not_turn_undefined_risk_into_zero(
    opportunities: pd.DataFrame,
) -> None:
    evaluated = with_decision_outcomes(
        opportunities, np.full(len(opportunities), "abstain")
    )
    bounds = cluster_bootstrap_bounds(evaluated, replicates=32, seed=7)
    assert bounds["clusters"] == 2
    assert bounds["zero_authorized_replicates"] == 32
    assert bounds["coverage_lcb95"] == bounds["coverage_ucb95"] == 0
    assert bounds["far_ucb95"] is None
    assert bounds["alr_ucb95"] is None
