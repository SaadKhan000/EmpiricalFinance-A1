# Empirical Finance - Assignment 1, Question 3 (1 point)
#
# Compute the AVERAGE RELATIVE QUOTED SPREAD of Apple (AAPL), in BASIS POINTS,
# over all trades on Wednesday, April 17, 2024.
#
#   relative quoted spread = (ask - bid) / midpoint * 10,000
#
# - FIRST paste the TAQ data link from Canvas (see GET THE DATA below).
#   Then the data is loaded for you. One row = one trade.
#   NBB = best bid, NBO = best ask, midpoint = (NBB + NBO) / 2, all in $,
#   in force just before the trade.
# - We want the FULL spread (ask - bid), not the half-spread.
# - Store your answer (one number) in the variable quoted_bps
#   (replace None with your code).
#
# SAVE the file first (Ctrl+S), then check your answer in the terminal:   pytest test_Q3.py
# (Hint: look back at Part 1 of the Lecture 5 class code. We did MSFT; you do AAPL.)

import pandas as pd
import os
import urllib.request

# ---------------------------------------------------------------------
# GET THE DATA: paste the TAQ data link from Canvas between the quotes
# (the link ends in dl=1). The file is downloaded only the first time.
# ---------------------------------------------------------------------
data_link = ""

# (do not change the lines below)
data_file = "A1_AAPL_TAQ.parquet"
if not os.path.exists(data_file):                       # only the first time
    if not data_link:                                   # no link pasted yet
        raise RuntimeError("STOP: paste the TAQ data link from Canvas into data_link "
                           "(under GET THE DATA), save, and run again.")
    urllib.request.urlretrieve(data_link, data_file)
try:
    df = pd.read_parquet(data_file)
except Exception:
    os.remove(data_file)                                # delete the bad download
    raise RuntimeError("STOP: the data did not download. Copy the TAQ data link from "
                       "Canvas again (it must end in dl=1), paste it between the quotes, "
                       "save, and run again.")

# ---------------------------------------------------------------------
# YOUR CODE BELOW
# ---------------------------------------------------------------------

quoted_bps = None
