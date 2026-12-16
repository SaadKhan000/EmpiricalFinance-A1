# Test for Question 2. Run in the terminal:   pytest test_Q2.py
# (Do not change this file.)
import numpy as np
from Q2 import all_means


def test_Q2():
    assert all_means is not None, "all_means is still None: write your code in Q2.py"
    assert not np.isclose(all_means["AAPL"], 0.00055262, rtol=1e-3), \
        "Close! Your answer is in decimals: multiply by 100 to get percent"
    assert np.isclose(all_means["AAPL"], 0.055262, rtol=1e-3), "wrong value for AAPL"
    assert np.isclose(all_means["MSFT"], 0.0694448, rtol=1e-3), "wrong value for MSFT"
    assert np.isclose(all_means["SPY"], 0.07268, rtol=1e-3), "wrong value for SPY"
