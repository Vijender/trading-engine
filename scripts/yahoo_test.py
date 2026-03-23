from backend.data.data_yahoo import compute_iv_rank, get_snapshot_from_yahoo
from backend.data.data_yahoo_option import get_earnings_date, pick_expiry, get_option_chain
from backend.engine.spreads.builder import build_credit_spread
print(f"Testing yahoo Client")

#exp_date = pick_expiry("MU", 3)
#call, puts = get_option_chain("MU", exp_date)
#print(exp_date)
#print(call)

#spread = build_credit_spread("MU", 2, otm_percent=None,width=5)
#print(spread)

snapshot = get_snapshot_from_yahoo("MU")
print(snapshot)
