"""Tests for fxlib.forwards."""

import pytest

from fxlib import forward_points


def test_forward_points_eurusd() -> None:
    # 1.0912 - 1.0850 = 0.0062 -> 62 pips at pip sizer 0.0001
    assert forward_points(1.0850, 1.0912) == pytest.approx(62.0)


def test_forward_points_usdjpy_uses_jpy_pip_size() -> None:
    # 151.20 - 150.00 = 1.20 -> 120 pips at pip size 0.01
    assert forward_points(150.00, 151.20, pip_size=0.01) == pytest.approx(120.0)


def test_forward_points_negative_when_outright_below_spot() -> None:
    assert forward_points(1.2700, 1.2650) == pytest.approx(-50.0)
