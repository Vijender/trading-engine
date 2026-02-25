from dataclasses import dataclass

@dataclass
class MarketSnapshot:
    ticker: str
    price: float
    iv: float
    iv_rank: float
    days_to_earnings: int
    today_move_pct: float
    sma20: int
    sma50: int


@dataclass
class CreditSpread:
    ticker: str
    short_strike: float
    long_strike : float
    width: float
    credit: float
    expiry: str
    liquidity_score: float
    bid: float
    ask: float
    option_type: str = "PUT"   # or "CALL"

    def __int__(self, ticker, short_strike, long_strike, width, credit,
                expiry, liquidity_score, bid, ask, option_type="PUT"):
        self.ticker = ticker
        self.short_strike = short_strike
        self.long_strike = long_strike
        self.width = width
        self.credit = credit
        self.expiry = expiry
        self.option_type = option_type

        # raw market data
        self.bid = bid
        self.ask = ask
        self.liquidity_score = liquidity_score

        # computed fields (filled later)
        self.credit = None
        self.max_loss = None
        self.max_gain = None
        self.risk_reward = None
        self.otm_percent = None
        self.dte = None
        self.bid_ask_width_pct = None
        self.iv_rank = None
        self.underlying_price = None
        self.has_earnings = None
        self.underlying_price = None
        self.short_delta = None
        self.ev = None
        self.iv = None

    @classmethod
    def put_credit(cls, ticker, short, long, credit, expiry, liquidity_score, bid, ask):
        width = abs(short - long)
        return cls(
            ticker=ticker,
            short_strike=short,
            long_strike=long,
            width=width,
            credit=credit,
            expiry=expiry,
            liquidity_score=liquidity_score,
            bid=bid,
            ask=ask,
            option_type="PUT",
        )

    @classmethod
    def call_credit(cls, ticker, short, long, credit, expiry, liquidity_score, bid, ask):
        width = abs(short - long)
        return cls(
            ticker=ticker,
            short_strike=short,
            long_strike=long,
            width=width,
            credit=credit,
            expiry=expiry,
            liquidity_score=liquidity_score,
            bid=bid,
            ask=ask,
            option_type="CALL",
        )