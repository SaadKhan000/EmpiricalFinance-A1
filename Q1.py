# Empirical Finance - Assignment 1, Question 1 (1 point)
#
# Compute the AVERAGE DAILY RETURN of Apple (Ticker "AAPL") in 2025, in PERCENT.
#
# - FIRST paste the CRSP data link from Canvas (see GET THE DATA below).
#   Then the data is loaded for you (same CRSP data as Lectures 1 and 2).
# - DlyRet is in decimals (0.01 = 1%), so multiply by 100 to get percent.
# - Store your answer in the variable aapl_mean (replace None with your code).
#
# SAVE the file first (Ctrl+S), then check your answer in the terminal:   pytest test_Q1.py
# (Hint: look back at the Lecture 2 class code.)

import pandas as pd
import os
import urllib.request

# ---------------------------------------------------------------------
# GET THE DATA: paste the CRSP data link from Canvas between the quotes
# (the link ends in dl=1). The file is downloaded only the first time.
# ---------------------------------------------------------------------
data_link = ""

# (do not change the lines below)
data_file = "A1_CRSP_data.parquet"
if not os.path.exists(data_file):                       # only the first time
    if not data_link:                                   # no link pasted yet
        raise RuntimeError("STOP: paste the CRSP data link from Canvas into data_link "
                           "(under GET THE DATA), save, and run again.")
    urllib.request.urlretrieve(data_link, data_file)
try:
    df = pd.read_parquet(data_file)
except Exception:
    os.remove(data_file)                                # delete the bad download
    raise RuntimeError("STOP: the data did not download. Copy the CRSP data link from "
                       "Canvas again (it must end in dl=1), paste it between the quotes, "
                       "save, and run again.")

# ---------------------------------------------------------------------
# YOUR CODE BELOW
# ---------------------------------------------------------------------

aapl_mean = None
