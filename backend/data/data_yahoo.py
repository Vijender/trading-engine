import numpy as np
import yfinance as yf
from backend.engine.spreads.models import MarketSnapshot
import pandas as pd
from core.logger import get_logger

logger = get_logger(__name__)

def extract_earnings_date(earnings):
    # Case 1: DataFrame
    if isinstance(earnings, pd.DataFrame):
        if "Earnings Date" in earnings.index:
            return earnings.loc["Earnings Date"][0]

    # Case 2: Dictionary
    if isinstance(earnings, dict):
        if "Earnings Date" in earnings:
            val = earnings["Earnings Date"]
            # Sometimes it's a list
            if isinstance(val, list) and len(val) > 0:
                return val[0]
            return val

    # Fallback
    return None


def compute_iv_rank(ticker):
    """
    Compute IV Rank using Yahoo Finance's implied volatility fields:
    - Current ATM IV
    - 52-week IV high
    - 52-week IV low
    """
    try:
        tk = yf.Ticker(ticker)
        expiry = tk.options[0]  # nearest expiry
        chain = tk.option_chain(expiry)

        calls = chain.calls
        puts = chain.puts

        # ATM strike
        price = tk.history(period="1d")["Close"].iloc[-1]
        calls["diff"] = abs(calls["strike"] - price)
        puts["diff"] = abs(puts["strike"] - price)

        atm_call_iv = calls.sort_values("diff").iloc[0]["impliedVolatility"]
        atm_put_iv = puts.sort_values("diff").iloc[0]["impliedVolatility"]

        hist = yf.download(ticker, period="1y", interval="1d")
        hist["returns"] = hist["Close"].pct_change()
        hv_series = hist["returns"].rolling(20).std() * np.sqrt(252)
        hv_series = hv_series.dropna()

        iv_today = float((atm_call_iv + atm_put_iv) / 2)

        hv_min = hv_series.min()
        hv_max = hv_series.max()

        if hv_max == hv_min:
            iv_rank = 0
        else:
            iv_rank = (iv_today - hv_min) / (hv_max - hv_min) * 100


        iv_rank = max(0, min(100, iv_rank))
        return iv_today, iv_rank

    except Exception as e:
        print(f"IV Rank error for {ticker}: {e}")
        return None

def get_snapshot_from_yahoo(ticker: str) -> MarketSnapshot:

    data = yf.Ticker(ticker)
    hist = data.history(period="2y", interval="1d")

    price = data.history_metadata["regularMarketPrice"]
    prev_price = data.history_metadata["chartPreviousClose"]
    today_move_pct = (price - prev_price) / prev_price * 100

    # Earnings date

    info = data.info
    skip_earnings = False
    if info.get("quoteType") == "ETF":
        skip_earnings = True

    days_to_earnings = 999
    if not skip_earnings:
        earnings = data.calendar
        earnings_date = extract_earnings_date(earnings)
        if earnings_date:
            days_to_earnings = (earnings_date - hist.index[-1].date()).days

    iv_today, iv_rank = compute_iv_rank(ticker)

    return MarketSnapshot(
        ticker=ticker,
        price=float(price),
        days_to_earnings=int(days_to_earnings),
        today_move_pct=float(today_move_pct),
        iv=iv_today,
        iv_rank=iv_rank
    )