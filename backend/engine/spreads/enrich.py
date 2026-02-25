
from backend.engine.spreads.models import CreditSpread
from datetime import datetime
from backend.data.data_yahoo_option import get_earnings_date
from math import log, sqrt, exp
from scipy.stats import norm


def compute_delta(S, K, T, r, iv, option_type):
    d1 = (log(S / K) + (r + 0.5 * iv**2) * T) / (iv * sqrt(T))

    if option_type == "CALL":
        return norm.cdf(d1)
    else:  # PUT
        return norm.cdf(d1) - 1


# Compute the fields
def enrich_spread(spread: CreditSpread, underlying_price, iv_rank, iv):
    # 1. OTM %
    if spread.option_type == "PUT":
        spread.otm_percent = ((underlying_price - spread.short_strike) / underlying_price) * 100
    else:  # CALL credit spread
        spread.otm_percent = ((spread.short_strike - underlying_price) / underlying_price) * 100

    # 2. DTE
    exp = datetime.fromisoformat(spread.expiry)
    spread.dte = (exp - datetime.now()).days

    # 3. Bid/Ask width %
    spread.bid_ask_width_pct = ((spread.ask - spread.bid) / ((spread.ask + spread.bid) / 2)) * 100

    # 4. IV Rank
    spread.iv_rank = iv_rank
    spread.iv = iv

    # 5. Credit
    spread.max_gain = spread.credit

    # 6. Risk/Reward
    spread.max_loss = spread.width - spread.credit
    print(f"{spread.width} {spread.credit}")

    print(f"{spread.max_gain} {spread.max_loss}")

    if spread.max_loss > 0:
        spread.risk_reward = spread.max_gain / spread.max_loss
    else:
        spread.risk_reward = None  # invalid spread

    # 7. Earnings date
    earnings_date = get_earnings_date(spread.ticker)

    exp = datetime.fromisoformat(spread.expiry).date()

    spread.has_earnings = (
            earnings_date is not None and earnings_date <= exp
    )
    spread.underlying_price = underlying_price

    short_delta = compute_delta(
        S=spread.underlying_price,
        K=spread.short_strike,
        T=spread.dte / 365,
        r=0.05,
        iv=spread.iv,
        option_type=spread.option_type)

    spread.short_delta = short_delta
    pop = 1 - abs(short_delta)          # e.g. delta -0.15 → POP ≈ 0.85
    pwin = pop
    ploss = 1 - pwin

    max_loss = spread.width - spread.credit
    ev = (pwin * spread.credit) - (ploss * max_loss)
    spread.ev = ev

    return spread
