
from backend.engine.spreads.models import CreditSpread
from core.logger import get_logger

logger = get_logger(__name__)

def grade_from_score(score):
    if score >= 8: return "A"
    if score >= 6: return "B"
    if score >= 4: return "C"
    if score >= 2: return "D"
    return "F"

def normalize_credit(c):
    return max(0, min(10, c))

def normalize_otm(o):
    return max(0, min(10, o))

def normalize_rr(rr):
    return max(0, min(10, 10 - rr))

# Liquidity Score
# - Tight spreads (0.05 → 9.5)
# - Moderate spreads (0.40 → 6.0)
# - Wide spreads (0.80 → 2.0)
# - Extremely wide spreads (>1.0 → 0)
def compute_liquidity_score(ask, bid):
    spread_width = max(ask - bid, 0)
    return round(max(0, min(10, 10 - (spread_width * 10))), 2)

def compute_otm_percent(spread, price):
    if spread.option_type == "PUT":
        return ((price - spread.short_strike) / price) * 100
    else:  # CALL credit spread
        return ((spread.short_strike - price) / price) * 100

def compute_color(decision):
    if decision == "TRADE":
        return "green"
    if decision == "WATCH":
        return "blue"
    return "red"

def compute_overall_score(spread: CreditSpread):
    liquidity_score = spread.liquidity_score
    credit = spread.credit
    otm_percent = spread.otm_percent
    risk_reward = spread.risk_reward
    overall_score = (
            0.4 * liquidity_score +
            0.3 * normalize_credit(credit) +
            0.2 * normalize_otm(otm_percent) +
            0.1 * normalize_rr(risk_reward)
    )
    if spread.ev <= 0:
        score_ev = -2
    elif spread.ev < 0.5:
        score_ev = 0
    elif spread.ev < 1.0:
        score_ev = 1
    else:
        score_ev = 2

    return overall_score + score_ev

def compute_ai_score(spread: CreditSpread):

    otm = spread.otm_percent
    dte = spread.dte
    width = spread.bid_ask_width_pct
    ivr = spread.iv_rank
    rr = spread.risk_reward

    # OTM score (higher is safer)
    if otm >= 15: otm_score = 10
    elif otm >= 10: otm_score = 9
    elif otm >= 7: otm_score = 8
    elif otm >= 5: otm_score = 6
    elif otm >= 3: otm_score = 3
    else: otm_score = 0

    # DTE score
    if 10 <= dte <= 30: dte_score = 10
    elif 7 <= dte < 10: dte_score = 8
    elif 5 <= dte < 7: dte_score = 5
    else: dte_score = 2

    # Liquidity score (lower width is better)
    if width <= 2: liq_score = 10
    elif width <= 4: liq_score = 7
    elif width <= 6: liq_score = 4
    else: liq_score = 1

    # IV rank score
    if 30 <= ivr <= 60: iv_score = 10
    elif 20 <= ivr < 30: iv_score = 7
    elif 15 <= ivr < 20: iv_score = 4
    elif ivr < 15: iv_score = 2
    else: iv_score = 5  # very high IV


    # Risk/reward score
    if rr >= 0.35: rr_score = 10
    elif rr >= 0.30: rr_score = 8
    elif rr >= 0.25: rr_score = 6
    elif rr >= 0.20: rr_score = 4
    else: rr_score = 1

    return (otm_score + dte_score + liq_score + iv_score + rr_score) / 5.0
