import pytest
from src.supplier_score import score_suppliers

BASE = [
    {"supplier": "A", "price": "100", "delivery_days": "3", "rating": "4.5", "defect_rate": "0.5"},
    {"supplier": "B", "price": "90", "delivery_days": "6", "rating": "4.0", "defect_rate": "1.0"},
]

def test_ranking_sorted_desc():
    res = score_suppliers(BASE)
    assert res[0]["score"] >= res[1]["score"]

def test_scores_in_range():
    for r in score_suppliers(BASE):
        assert 0 <= r["score"] <= 100

def test_single_supplier_gets_full_score():
    assert score_suppliers(BASE[:1])[0]["score"] == 100.0

def test_empty_input_raises():
    with pytest.raises(ValueError):
        score_suppliers([])

def test_invalid_price_raises():
    bad = [dict(BASE[0], price="0")]
    with pytest.raises(ValueError):
        score_suppliers(bad)

def test_explanation_sums_to_total():
    r = score_suppliers(BASE)[0]
    assert abs(r["price"] + r["delivery"] + r["rating"] + r["quality"] - r["score"]) < 0.2

import random
from src.supplier_score import WEIGHTS

def test_weights_sum_to_one():
    assert abs(sum(WEIGHTS.values()) - 1.0) < 1e-9

def test_order_independence():
    rows = [dict(BASE[0], supplier="A"), dict(BASE[1], supplier="B"),
            {"supplier": "C", "price": "95", "delivery_days": "4", "rating": "3.9", "defect_rate": "2.0"}]
    shuffled = rows[:]
    random.Random(1).shuffle(shuffled)
    a = {r["supplier"]: r["score"] for r in score_suppliers(rows)}
    b = {r["supplier"]: r["score"] for r in score_suppliers(shuffled)}
    assert a == b

def test_name_does_not_affect_score():
    renamed = [dict(BASE[0], supplier="ООО Новая"), dict(BASE[1], supplier="ИП Петров")]
    a = sorted(r["score"] for r in score_suppliers(BASE))
    b = sorted(r["score"] for r in score_suppliers(renamed))
    assert a == b
