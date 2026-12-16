# Test for Question 1. Run in the terminal:   pytest test_Q1.py
# (Do not change this file.)
import numpy as np
from Q1 import aapl_mean


def test_Q1():
    assert aapl_mean is not None, "aapl_mean is still None: write your code in Q1.py"
    assert not np.isclose(aapl_mean, 0.00055262, rtol=1e-3), \
        "Close! Your answer is in decimals: multiply by 100 to get percent"
    assert np.isclose(aapl_mean, 0.055262, rtol=1e-3), \
        "aapl_mean is not the average daily return of AAPL in percent"
