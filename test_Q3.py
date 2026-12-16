# Test for Question 3. Run in the terminal:   pytest test_Q3.py
# (Do not change this file.)
import numpy as np
from Q3 import quoted_bps


def test_Q3():
    assert quoted_bps is not None, "quoted_bps is still None: write your code in Q3.py"
    assert np.ndim(quoted_bps) == 0, "quoted_bps should be ONE number: did you forget .mean()?"
    assert not np.isclose(quoted_bps, 0.0000768712, rtol=1e-3), \
        "Close! Your answer is in decimals: multiply by 10,000 to get basis points"
    assert not np.isclose(quoted_bps, 0.384356, rtol=1e-3), \
        "Close! That is the HALF-spread: we want the full spread (ask - bid)"
    assert not np.isclose(quoted_bps, 1.301428, rtol=1e-3), \
        "Close! That is the spread in cents: divide by the midpoint to get a relative spread"
    assert np.isclose(quoted_bps, 0.768712, rtol=1e-3), "wrong value for quoted_bps"
