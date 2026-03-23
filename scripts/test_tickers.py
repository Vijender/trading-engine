from backend.engine.spreads.scanner import build_credit_spread, build_expiry_comparison_for_ticker
import time

TEST_TICKERS = [
    "SPY",
    "QQQ",
    "AAPL",
    "AMD",
    "NVDA",
    "TSLA",
    "META"
]

def run_batch_test():

    for ticker in TEST_TICKERS:
        try:
            print(f"\nRunning analysis for {ticker}")

            result = build_expiry_comparison_for_ticker(ticker)
            print(result)
            if result:
                print(f"{ticker} SUCCESS")
            else:
                print(f"{ticker} NO TRADE")

        except Exception as e:
            print(f"{ticker} FAILED: {e}")

        time.sleep(2)  # avoid Yahoo throttling


if __name__ == "__main__":
    run_batch_test()