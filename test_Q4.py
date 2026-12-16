# Test for Question 4. Run in the terminal:   pytest test_Q4.py
# (Do not change this file.)
import numpy as np
from Q4 import eff_bps


def test_Q4():
    assert eff_bps is not None, "eff_bps is still None: write your code in Q4.py"
    assert np.ndim(eff_bps) == 0, "eff_bps should be ONE number: did you forget .mean()?"
    assert not np.isclose(eff_bps, 0.0000318029, rtol=1e-3), \
        "Close! Your answer is in decimals: multiply by 10,000 to get basis points"
    assert not np.isclose(eff_bps, 0.0846328, rtol=1e-3), \
        "Close! Did you forget to multiply by direction?"
    assert not np.isclose(eff_bps, 0.636058, rtol=1e-3), \
        "Close! That is the FULL effective spread: we want the half-spread (no 2 *)"
    assert not np.isclose(eff_bps, 0.538575, rtol=1e-3), \
        "Close! That is in cents: divide by the midpoint to get a relative spread"
    assert np.isclose(eff_bps, 0.318029, rtol=1e-3), "wrong value for eff_bps"
