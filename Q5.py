# Empirical Finance - Assignment 1, Question 5 (1 point)
#
# Compute the AVERAGE PRICE IMPACT of Apple (AAPL) trades, in BASIS POINTS,
# over all trades on Wednesday, April 17, 2024, using the midpoint
# 5 seconds after each trade.
#
#   price impact = direction * (mid_5sec - midpoint) / midpoint * 10,000
#
# - FIRST paste the TAQ data link from Canvas (see GET THE DATA below).
#   Then the data is loaded for you. One row = one trade.
# - midpoint = midpoint just before the trade, mid_5sec = midpoint 5 seconds
#   later, direction = +1 buy, -1 sell (ready-made for you).
# - The last trades of the day have no mid_5sec (empty). That is fine:
#   .mean() skips empty values for you.
# - Store your answer (one number) in the variable impact_bps
#   (replace None with your code).
#
# SAVE the file first (Ctrl+S), then check your answer in the terminal:   pytest test_Q5.py
# (Hint: look back at Part 4 of the Lecture 5 class code. We did MSFT; you do AAPL.)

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

impact_bps = None
