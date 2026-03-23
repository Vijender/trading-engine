from backend.data.data_yahoo import get_snapshot_from_yahoo
from backend.configs.config import TICKER_RULES, PRESELECTED_TICKERS
from backend.engine.spreads.builder import build_credit_spread
from backend.engine.spreads.scoring import compute_ai_score, compute_overall_score, compute_color, grade_from_score
from backend.engine.spreads.rules import evaluate_trade
from core.logger import get_logger

logger = get_logger(__name__)

def get_credit_spread_category(option_type):
    if option_type == "PUT":
        return "Bull Put Credit"
    elif option_type == "CALL":
        return "Bear Call Credit"
    else:
        return "Unknown"


def get_weeks_out(ticker: str):
    rules = TICKER_RULES.get(ticker, {})
    return rules.get("weeks_out", TICKER_RULES["DEFAULT"]["weeks_out"])


def build_expiry_comparison_for_ticker(ticker: str):
    # Snapshot
    snapshot = get_snapshot_from_yahoo(ticker)
    # 2. Load rules ONCE
    weeks_out_list = get_weeks_out(ticker)

    rows = []
    for w in weeks_out_list:
        # compute expiry, strikes, credit, etc.
        spreads = build_credit_spread(
            ticker=ticker,
            weeks_out=w,
            otm_percent=None,
            width=5
        )
        if spreads is None:
            print("Could not build spread (missing strikes or credit).")
            continue

        for spread in spreads:
            expiry = spread.expiry              # datetime.date
            short_strike = spread.short_strike
            long_strike = spread.long_strike
            otm_percent = spread.otm_percent
            credit = spread.credit
            max_loss = spread.max_loss
            risk_reward = spread.risk_reward
            liquidity_score = spread.liquidity_score

            #overall score
            overall_score = compute_overall_score(spread)

            # ai score
            ai_score = compute_ai_score(spread)

            # Decisions and Reasons
            decision, reasons = evaluate_trade(snapshot, spread, overall_score, ai_score)
            final_reason =  ", ".join(reasons) if reasons else "All rules passed"
            color = compute_color(decision)

            rows.append({
                "option_type":spread.option_type,
                "option_type_desc":get_credit_spread_category(spread.option_type),
                "expiry": expiry,
                "weeks_out": w,
                "short_strike": short_strike,
                "long_strike": long_strike,
                "otm_percent": otm_percent,
                "spread": f"{spread.short_strike}/{spread.long_strike}",
                "credit": credit,
                "max_loss": max_loss,
                "risk_reward": risk_reward,
                "liquidity_score": liquidity_score,
                "overall_score": overall_score,
                "decision" : decision,
                "color": color,
                "grade": grade_from_score(overall_score),
                "reasons" : final_reason
            })

    if not rows:
        return None

    #Tradable decision
    tradable = [r for r in rows if r.get("decision") == "TRADE"]

    # pick best expiry
    if tradable:
        best = max(tradable, key=lambda r: r["overall_score"])
    else:
        best = max(rows, key=lambda r: r["overall_score"])

    return {
        "ticker": ticker,
        "price": snapshot.price,
        "weeks_out": weeks_out_list,
        "comparison_table": rows,
        "best_expiry": {
            "option_type": best["option_type"],
            "option_type_desc": best["option_type_desc"],
            "expiry": best["expiry"],
            "weeks_out": best["weeks_out"],
            "short_strike": best["short_strike"],
            "long_strike": best["long_strike"],
            "decision" : best["decision"],
            "overall_score": best["overall_score"],
            "otm_percent": best["otm_percent"],
            "risk_reward": best["risk_reward"],
            "liquidity_score": best["liquidity_score"],
            "credit": best["credit"],
            "grade": best["grade"],
            "reasons":  best["reasons"]
        },
        "preselected_tickers": PRESELECTED_TICKERS,
    }

def pick_best(rows):
    # Priority 1: TRADE
    trade = [r for r in rows if r["decision"] == "TRADE"]
    if trade:
        return max(trade, key=lambda r: r["overall_score"])

    # Priority 2: WATCH
    watch = [r for r in rows if r["decision"] == "WATCH"]
    if watch:
        return max(watch, key=lambda r: r["overall_score"])

    # Priority 3: SKIP (fallback)
    return max(rows, key=lambda r: r["overall_score"])
