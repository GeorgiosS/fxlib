"""Forward-point helpers."""


def forward_points(spot: float, outright: float, pip_size: float = 1e-4) -> float:
    """Return forward points in pips: (outright - spot) / pip_size.

    pip_size = 0.0001 for most pairs (e.g EURUSD) and 0.01 for JPY pairs.
    """
    return (outright - spot) / pip_size
