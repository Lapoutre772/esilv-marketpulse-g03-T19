import pytest

from analytics import (
    align_series,
    calculate_base_100,
    calculate_period_return,
    calculate_relative_performance,
)


def test_align_series():
    instrument = [
        {"date": "2026-09-01"},
        {"date": "2026-09-02"},
    ]
    benchmark = [
        {"date": "2026-09-02"},
        {"date": "2026-09-03"},
    ]

    a, b = align_series(instrument, benchmark)

    assert a == b == [{"date": "2026-09-02"}]


def test_period_return():
    prices = [{"close": 100}, {"close": 110}]

    assert calculate_period_return(prices) == pytest.approx(10)


def test_base_100_single_price():
    prices = [{"date": "2026-09-01", "ticker": "AAPL", "close": 150}]

    assert calculate_base_100(prices)[0]["value"] == 100


def test_period_return_zero():
    prices = [{"close": 0}, {"close": 110}]

    with pytest.raises(ValueError):
        calculate_period_return(prices)


def test_relative_performance():
    assert calculate_relative_performance(6, 2) == 4


def test_price_change():
    from analytics import calculate_price_change

    prices = [{"close": 100}, {"close": 115}]
    assert calculate_price_change(prices) == 15


def test_price_change_empty():
    from analytics import calculate_price_change

    with pytest.raises(ValueError):
        calculate_price_change([])
