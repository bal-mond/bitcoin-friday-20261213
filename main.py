# Candidates judged vs criteria (dated number+reason > exact figure >
# concrete market reason > clarity > signal over hype):
# A) "$120,000 Friday - ETF inflows": exact but round and generic.
# B) "$112,450 Friday Dec 18 - quarterly expiry pinning": exact, dated,
#    one checkable mechanism traders recognise. WINNER, tightened next.
# C) range/direction call: loses on exact-figure criterion outright.
import os

TEXT = (
    "BTC $112,450 on Friday Dec 18: quarterly options/futures expiry pins "
    "spot near max pain as dealer gamma hedging damps moves into settlement."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
