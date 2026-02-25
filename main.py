from backend.data.data_yahoo import  get_snapshot_from_yahoo
from backend.engine.spreads.builder import build_credit_spread
from backend.engine.spreads.rules import evaluate_trade
from backend.engine.spreads.expiry_analysis import build_expiry_comparison_for_ticker
def main():
    # For today: hardcode one example. Later: plug in real data.
    ticker = "MU"
    snapshot = get_snapshot_from_yahoo(ticker)
    print(f"Market Snapshot - {snapshot}")
    rows = []
    for w in [2, 3, 4, 5, 6]:

        spread = build_credit_spread(
            ticker=ticker,
            weeks_out=w,
            otm_percent=None,
            width=5
        )
        if spread is None:
            print("main- Could not build spread (missing strikes or credit).")
            return

        otm_percent =  round(spread.otm_percent(snapshot.price), 2)

        print("Ticker:", snapshot.ticker)
        print("Price:", snapshot.price)
        print("OTM %:", otm_percent)
        print("Max gain:", spread.max_gain)
        print("Max loss:", spread.max_loss)
        print("Exp Week:", spread.expiry)
        print("Risk/Reward:", round(spread.risk_reward, 2))

        decision, reasons = evaluate_trade(snapshot, spread)
        overall_score = 0

        if decision:
            print("DECISION: TRADE ✅")
        else:
            print("DECISION: SKIP ❌")
            print("Reasons:")
            for r in reasons:
                print(" -", r)
        rows.append({
            "ticker": snapshot.ticker,
            "price" : snapshot.price,
            "expiry": spread.expiry,
            "weeks_out": w,
            "short_strike": spread.short_strike,
            "otm": otm_percent,
            "credit": round(spread.credit, 2),
            "max_gain": round(spread.max_gain, 2),
            "max_loss": round(spread.max_loss, 2),
            "rr": round(spread.risk_reward, 2),
            "overall_score": overall_score,
            "decision": decision,
            "reasons": reasons
        })
    for r in rows:
        print(r)


def build_spread():
    ticker = "NVDA"
    response = build_expiry_comparison_for_ticker(ticker)
    print(response)

if __name__ == "__main__":
    main()
    build_spread()
