"""Model a simple thrust curve from tabulated data."""
from bisect import bisect_right

class ThrustCurve:
    """Linear-interpolation thrust curve from time/thrust pairs."""

    def __init__(self, times: list[float], thrusts: list[float]):
        if len(times) != len(thrusts) or len(times) < 2:
            raise ValueError("Need at least 2 matched time/thrust points")
        self.times = times
        self.thrusts = thrusts

    def at(self, t: float) -> float:
        """Return interpolated thrust (N) at time t (s)."""
        if t <= self.times[0]:
            return self.thrusts[0]
        if t >= self.times[-1]:
            return self.thrusts[-1]
        i = bisect_right(self.times, t) - 1
        frac = (t - self.times[i]) / (self.times[i+1] - self.times[i])
        return self.thrusts[i] + frac * (self.thrusts[i+1] - self.thrusts[i])
