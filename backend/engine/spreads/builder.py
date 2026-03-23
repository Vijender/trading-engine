from backend.configs.config import TICKER_RULES
from backend.engine.spreads.models import CreditSpread, MarketSnapshot
from backend.data.data_yahoo_option import pick_expiry, get_option_chain, get_bid_ask, get_mid
import yfinance as yf
from backend.engine.spreads.enrich import enrich_spread
from backend.engine.spreads.scoring import compute_ai_score, compute_liquidity_score, compute_otm_percent
from datetime import datetime
from backend.engine.spreads.spread_type_selector import auto_select_option_type
import json
from backend.data.data_yahoo import compute_iv_rank
from core.logger import get_logger

logger = get_logger(__name__)

def compute_credit(short_bid, short_ask, long_bid, long_ask):

    short_mid = get_mid(short_bid, short_ask)
    long_mid  = get_mid(long_bid, long_ask)

    if short_mid is None or long_mid is None:
        return None

    return short_mid - long_mid


def compute_dte(expiry):
    exp = datetime.fromisoformat(expiry)
    today = datetime.now()
    return (exp - today).days

def compute_bidask_width_pct(s):
    # fallback: assume 3% width for liquid tickers
    return s.get("bidAskWidthPct", 3)

def pick_credit_spread_strikes(option_type, chain, price, otm_percent, width):
    if option_type == "PUT":
        return pick_put_credit_strikes(chain['puts'], price, otm_percent, width)
    else:
        return pick_call_credit_strikes(chain['calls'], price, otm_percent, width)

def pick_put_credit_strikes(puts, price, otm_percent, width):
    ideal_short = price * (1 - otm_percent/100)
    short_strike = snap_to_strike(puts['strike'].tolist(), ideal_short)

    ideal_long = short_strike - width
    long_strike = snap_to_strike(puts['strike'].tolist(), ideal_long)

    return short_strike, long_strike

def pick_call_credit_strikes(calls, price, otm_percent, width):
    ideal_short = price * (1 + otm_percent / 100)
    short_strike = snap_to_strike(calls['strike'].tolist(), ideal_short)

    ideal_long = short_strike + width
    long_strike = snap_to_strike(calls['strike'].tolist(), ideal_long)

    return short_strike, long_strike

def get_short_delta(options, short_strike) :

    short_row = options[options["strike"] == short_strike].iloc[0]
    short_delta = float(short_row["delta"])

    return short_delta



def snap_to_strike(available_strikes, target):
    # available_strikes is a list like [330, 335, 340, ...]
    return min(available_strikes, key=lambda x: abs(x - target))

def build_call_put_credit_spread(option_type, chain, ticker, width, expiry, short_strike, long_strike) :
    short_quote = get_bid_ask(chain, short_strike)
    long_quote = get_bid_ask(chain, long_strike)

    if short_quote is None or long_quote is None:
        return None  # skip building this spread

    short_bid, short_ask = short_quote
    long_bid, long_ask   = long_quote

    credit = compute_credit(short_bid, short_ask, long_bid, long_ask)
    if credit <= 0 or credit > width:
        return None

    liquidity_score = round(compute_liquidity_score(short_ask, short_bid), 2)
    spread = CreditSpread(
        ticker=ticker,
        short_strike=short_strike,
        long_strike=long_strike,
        width=width,
        credit=credit,
        expiry=expiry,
        liquidity_score=liquidity_score,
        bid=short_bid,
        ask=short_ask,
        option_type=option_type
    )

    return spread

def build_credit_spread(ticker, weeks_out, otm_percent=None, width=None):
    try:
        rules = TICKER_RULES.get(ticker, {})
        # Override user inputs with config defaults if not provided
        min_otm_percent = rules.get("min_otm_percent", 10)
        max_risk_reward = rules.get("max_risk_reward", 3.0)

        # Use otm_percent if provided, else use min_otm_percent
        otm_percent = otm_percent or min_otm_percent

        t = yf.Ticker(ticker)
        price = float(t.info.get("regularMarketPrice") or t.fast_info["last_price"])
        iv, iv_rank = compute_iv_rank(ticker)
        # Get live price
        #    price = yf.Ticker(ticker).history(period="2d")["Close"].iloc[-1]

        logger.info(json.dumps({
            "module": "build_credit_spread",
            "ticker": ticker,
            "closes": price
        }))

        #Get Expiry Week
        expiry = pick_expiry(ticker, weeks_out)
        #Calls and puts
        calls, puts = get_option_chain(ticker, expiry)

        #short_strike, long_strike = pick_put_credit_strikes(puts, price, otm_percent, width)
        #Select Option type
        option_type = auto_select_option_type(iv_rank)
        spreads = []
        if option_type in ("PUT", "BOTH"):
            put_short, put_long = pick_put_credit_strikes(puts, price, otm_percent, width)
            spread = build_call_put_credit_spread("PUT", puts, ticker, width, expiry, put_short, put_long)

            if spread:
                put_spread = enrich_spread(spread, price, iv_rank, iv)
                put_spread.otm_percent = compute_otm_percent(put_spread, price)
                spreads.append(put_spread)

        if option_type in ("CALL", "BOTH"):
            call_short, call_long = pick_call_credit_strikes(calls, price, otm_percent, width)
            spread = build_call_put_credit_spread("CALL", calls, ticker, width, expiry, call_short, call_long)
            if spread:
                call_spread = enrich_spread(spread, price, iv_rank, iv)
                call_spread.otm_percent = compute_otm_percent(call_spread, price)
                spreads.append(call_spread)

    except Exception as e:
        logger.error(json.dumps({
            "module": "build_credit_spread_ERR",
            "ticker": ticker,
            "error": str(e)
        }))
        return None, None, None

    return spreads

