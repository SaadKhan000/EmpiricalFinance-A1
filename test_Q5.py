# Test for Question 5. Run in the terminal:   pytest test_Q5.py
# (Do not change this file.)
import numpy as np
from Q5 import impact_bps


def test_Q5():
    assert impact_bps is not None, "impact_bps is still None: write your code in Q5.py"
    assert np.ndim(impact_bps) == 0, "impact_bps should be ONE number: did you forget .mean()?"
    assert not np.isnan(impact_bps), \
        "impact_bps is nan: use .mean() on the column (it skips the empty mid_5sec values)"
    assert not np.isclose(impact_bps, 0.0000185353, rtol=1e-3), \
        "Close! Your answer is in decimals: multiply by 10,000 to get basis points"
    assert not np.isclose(impact_bps, -0.0482801, rtol=1e-3), \
        "Close! Did you forget to multiply by direction?"
    assert not np.isclose(impact_bps, 0.132270, rtol=1e-3), \
        "Close! That is the REALIZED spread (price - mid_5sec): we want mid_5sec - midpoint"
    assert np.isclose(impact_bps, 0.185353, rtol=1e-3), "wrong value for impact_bps"
