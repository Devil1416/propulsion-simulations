"""Tsiolkovsky rocket equation and staging utilities."""
import math

def delta_v(isp: float, m0: float, mf: float, g0: float = 9.80665) -> float:
    """
    Compute delta-v via Tsiolkovsky equation.
    isp: specific impulse (s), m0: initial mass (kg), mf: final mass (kg).
    """
    if mf <= 0 or m0 <= mf:
        raise ValueError("m0 must be > mf > 0")
    return isp * g0 * math.log(m0 / mf)

def mass_ratio(delta_v: float, isp: float, g0: float = 9.80665) -> float:
    """Return required mass ratio m0/mf for a given delta-v."""
    return math.exp(delta_v / (isp * g0))

def staging_delta_v(stages: list[dict]) -> float:
    """
    Sum delta-v over multiple stages.
    Each stage dict: {'isp': float, 'm0': float, 'mf': float}
    """
    return sum(delta_v(s['isp'], s['m0'], s['mf']) for s in stages)
