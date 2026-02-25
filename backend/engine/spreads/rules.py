from backend.engine.spreads.models import MarketSnapshot, CreditSpread
from backend.configs.config import GLOBAL_RULES, TICKER_RULES
from backend.data.data_yahoo_option import  get_mid

def passes_earnings_filter(snapshot: MarketSnapshot) -> bool:
    return snapshot.days_to_earnings >= GLOBAL_RULES["min_days_to_earnings"]

def passes_iv_filter(snapshot: MarketSnapshot) -> bool:
    return snapshot.iv_rank >= GLOBAL_RULES["min_iv_rank"]

def passes_move_filter(snapshot: MarketSnapshot) -> bool:
    # avoid days like MU -50%
    return abs(snapshot.today_move_pct) <= 8.0

def passes_otm_filter(snapshot: MarketSnapshot, spread: CreditSpread) -> bool:
    rules = TICKER_RULES.get(snapshot.ticker, {"min_otm": 5.0})
    min_otm = rules["min_otm"]
    otm = spread.otm_percent(snapshot.price)
    return otm >= min_otm

def passes_risk_reward(spread: CreditSpread) -> bool:
    return spread.risk_reward <= GLOBAL_RULES["max_risk_reward"]

def evaluate_trade(snapshot: MarketSnapshot, spread: CreditSpread, overall_score, ai_score):
    reasons = []
    # Override user inputs with config defaults if not provided

    # Earnings filter
    if snapshot.days_to_earnings < GLOBAL_RULES["min_days_to_earnings"]:
        reasons.append(f"Earnings too close ({snapshot.days_to_earnings} days)")

    # IV filter
    if snapshot.iv_rank < GLOBAL_RULES["min_iv_rank"]:
        reasons.append(f"IV Rank too low ({snapshot.iv_rank})")

    # Move filter
    if abs(snapshot.today_move_pct) > 8.0:
        reasons.append(f"Underlying moved too much today ({snapshot.today_move_pct:.2f}%)")

    # OTM filter
    rules = TICKER_RULES.get(snapshot.ticker, {"min_otm_percent": 5.0})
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

    # OTM filter
    rules = TICKER_RULES.get(spread.ticker, {"min_otm_percent": 5.0})
    risk_reward = rules["max_risk_reward"]

# 1. Hard filters
    if spread.has_earnings:
        return "SKIP"
    if spread.iv_rank < 20:
        return "SKIP"

    if spread.otm_percent is None:
        return "SKIP"

    if spread.otm_percent < rules["min_otm_percent"]:
        return "SKIP"
    if spread.bid_ask_width_pct > 6:
        return "SKIP"
    if spread.risk_reward > risk_reward:
        return "SKIP"

    # ITM check
    if spread.option_type == "PUT" and spread.short_strike > spread.underlying_price:
        return "SKIP"
    if spread.option_type == "CALL" and spread.short_strike < spread.underlying_price:
        return "SKIP"

    # 2. EV hard filter
    if spread.ev <= 0:
        return "SKIP"

    # 3. AI Score safety gate
    if ai_score < 6.0:
        return "SKIP"

    # 4. Overall score quality gate
    if overall_score < 6.0:
        return "SKIP"

    # 5. Combined score
    final_score = 0.7 * overall_score + 0.3 * ai_score

    # 6. Combined score gate
    if final_score < 6.5:
        return "SKIP"

    # 7. EV decision influence
    if spread.ev >= 1.0 and final_score >= 7.0:
        return "TRADE"

    if 0 < spread.ev < 1.0 and final_score >= 6.5:
        return "WATCH"

    # Default
    if final_score < 6.5:
        return "SKIP"
    if final_score >= 7.5:
        return "TRADE"
    if final_score >= 6.5:
        return "WATCH"

    return "SKIP"
