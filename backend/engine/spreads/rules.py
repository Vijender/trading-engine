from backend.engine.spreads.models import MarketSnapshot, CreditSpread
from backend.configs.config import TICKER_RULES
from core.logger import get_logger

logger = get_logger(__name__)

def passes_earnings_filter(snapshot: MarketSnapshot) -> bool:
    return snapshot.days_to_earnings >= TICKER_RULES["DEFAULT"]["min_days_to_earnings"]

def passes_iv_filter(snapshot: MarketSnapshot) -> bool:
    return snapshot.iv_rank >= TICKER_RULES["DEFAULT"]["min_iv_rank"]

def passes_move_filter(snapshot: MarketSnapshot) -> bool:
    # avoid days like MU -50%
    return abs(snapshot.today_move_pct) <= 8.0

def passes_otm_filter(snapshot: MarketSnapshot, spread: CreditSpread) -> bool:
    rules = TICKER_RULES.get(snapshot.ticker, {"min_otm": 5.0})
    min_otm = rules["min_otm"]
    otm = spread.otm_percent(snapshot.price)
    return otm >= min_otm

def passes_risk_reward(spread: CreditSpread) -> bool:
    return spread.risk_reward <= TICKER_RULES["DEFAULT"]["max_risk_reward"]

def evaluate_trade(snapshot: MarketSnapshot, spread: CreditSpread, overall_score, ai_score):
    reasons = []

    if snapshot.ticker not in TICKER_RULES:
        logger.info(f"Using DEFAULT_RULES for {snapshot.ticker}")

    rules = {**TICKER_RULES["DEFAULT"], **TICKER_RULES.get(snapshot.ticker, {})}

    # Earnings filter
    if snapshot.days_to_earnings < rules["min_days_to_earnings"]:
        reasons.append(f"Earnings too close ({snapshot.days_to_earnings} days)")

    # IV filter
    if snapshot.iv_rank < rules["min_iv_rank"]:
        reasons.append(f"IV Rank too low ({snapshot.iv_rank})")

    # Move filter
    if abs(snapshot.today_move_pct) > 8.0:
        reasons.append(f"Underlying moved too much today ({snapshot.today_move_pct:.2f}%)")

    # OTM filter
    min_otm = rules["min_otm_percent"]
    otm = spread.otm_percent
    risk_reward = rules["max_risk_reward"]

    if otm < min_otm:
        reasons.append(f"OTM too small ({otm:.2f}% < required {min_otm}%)")

    # ITM check
    if spread.short_strike > snapshot.price:
        reasons.append("Spread is ITM (short strike above price)")

    # Risk/reward
    if spread.risk_reward > risk_reward:
        reasons.append(f"Risk/Reward too high ({spread.risk_reward:.2f})")

    # Liquidity rule
    if spread.liquidity_score < 5:
        reasons.append(f"Liquidity too low (score {spread.liquidity_score} < 5")

    final_score = final_decision(spread, overall_score, ai_score)

    # Final decision
    if reasons:
        return final_score, reasons
    return final_score, []

def final_decision(spread, overall_score, ai_score):

    # Load ticker rules or fallback
    rules = {**TICKER_RULES["DEFAULT"], **TICKER_RULES.get(spread.ticker, {})}
    min_otm = rules["min_otm_percent"]
    max_rr  = rules["max_risk_reward"]
    min_iv  = rules.get("min_iv_rank", 20)
    max_ba  = rules.get("max_bid_ask_pct", 6.0)
    min_liq = rules.get("min_liquidity_score", 4.0)

    # 1. Hard filters
    if spread.has_earnings:
        return "SKIP"

    if spread.iv_rank < min_iv:
        return "SKIP"

    if spread.otm_percent is None:
        return "SKIP"

    if spread.otm_percent < min_otm:
        return "SKIP"

    if spread.bid_ask_width_pct > max_ba:
        return "SKIP"

    # NEW: Liquidity hard filter
    if hasattr(spread, "liquidity_score"):
        if spread.liquidity_score < min_liq:
            return "SKIP"

    if spread.risk_reward > max_rr:
        return "SKIP"

    # ITM check
    if spread.option_type == "PUT" and spread.short_strike > spread.underlying_price:
        return "SKIP"

    if spread.option_type == "CALL" and spread.short_strike < spread.underlying_price:
        return "SKIP"

    # EV filter
    if spread.ev <= 0:
        return "SKIP"

    # 2. Score gates
    if ai_score < rules.get("ai_score_gate", 6.0):
        return "SKIP"

    if overall_score < rules.get("overall_score_gate", 6.0):
        return "SKIP"

    final_score = 0.7 * overall_score + 0.3 * ai_score

    if final_score < rules.get("combined_score_gate", 6.5):
        return "SKIP"

    # 3. EV influence
    trade_thresh = rules["decision_thresholds"]["trade"]
    watch_thresh = rules["decision_thresholds"]["watch"]

    if spread.ev >= rules.get("ev_trade_min", 1.0) and final_score >= trade_thresh:
        return "TRADE"

    if 0 < spread.ev < 1.0 and final_score >= watch_thresh:
        return "WATCH"

    # 4. Default fallback
    if final_score >= trade_thresh:
        return "TRADE"

    if final_score >= watch_thresh:
        return "WATCH"

    return "SKIP"
