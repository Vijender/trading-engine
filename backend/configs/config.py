TICKER_RULES = {
    "DEFAULT": {
        # Expiry selection
        "weeks_out": [2, 3, 4, 5],
        "allowed_widths": [5],
        # Hard filters
        "min_otm_percent": 5.0,
        "max_risk_reward": 3.0,
        "min_iv_rank": 20,
        "max_bid_ask_pct": 6.0,
        "min_liquidity_score": 4.0,
        "min_days_to_earnings": 7,
        "target_profit_pct": 0.5,

        # Score gates
        "ai_score_gate": 6.0,
        "overall_score_gate": 6.0,
        "combined_score_gate": 6.5,

        # EV influence
        "ev_trade_min": 1.0,

        # Decision thresholds
        "decision_thresholds": {
            "trade": 7.5,
            "watch": 6.5
        }
    },
    "MU": {
        "weeks_out": [2,3,4,5],
        "allowed_widths": [5],
        "min_otm_percent": 10,
        "max_risk_reward": 3.0,
        "min_liquidity_score": 4.0,
        "decision_thresholds": {
            "trade": 7.0,
            "watch": 6.0
        }
    },
    "NVDA": {
        "weeks_out": [1,2,3],
        "allowed_widths": [5, 10],
        "min_otm_percent": 4,
        "min_liquidity_score": 4.0,
        "max_risk_reward": 2.75,

        # NVDA tends to have higher credit and higher volatility
        "decision_thresholds": {
            "trade": 7.0,
            "watch": 6.0
        }
    },
    "AMD": {
        "weeks_out": [2,3,4,5],
        "allowed_widths": [5],
        "min_otm_percent": 8,
        "min_liquidity_score": 4.0,
        "max_risk_reward": 3.0,
        "decision_thresholds": {
            "trade": 7.0,
            "watch": 6.0
        }
    },
    "SPY": {
        "weeks_out": [2,3,4,5],
        "allowed_widths": [5],
        "min_otm_percent": 5,
        "min_liquidity_score": 4.0,
        "max_risk_reward": 2.5,

        # SPY is low beta → more conservative thresholds
        "decision_thresholds": {
            "trade": 7.5,
            "watch": 6.5
        }
    },
    "QQQ": {
        "weeks_out": [2,3,4,5],
        "allowed_widths": [5],
        "min_otm_percent": 6,
        "min_liquidity_score": 4.0,
        "max_risk_reward": 2.5,
        "decision_thresholds": {
            "trade": 7.0,
            "watch": 6.0
        }
    },
    "SNDK": {
        "weeks_out": [2,3,4,5],
        "allowed_widths": [5],
        "min_otm_percent": 8,
        "min_liquidity_score": 4.0,
        "max_risk_reward": 3.0,
        "decision_thresholds": {
            "trade": 7.0,
            "watch": 6.0
        }
    },
    "WDC": {
        "weeks_out": [2,3,4,5],
        "allowed_widths": [5],
        "min_otm_percent": 8,
        "min_liquidity_score": 4.0,
        "max_risk_reward": 3.0,
        "decision_thresholds": {
            "trade": 7.0,
            "watch": 6.0
        }
    },
    "TSLA": {
        "weeks_out": [2,3,4,5],
        "allowed_widths": [5],
        "min_otm_percent": 6,
        "min_liquidity_score": 4.0,
        "max_risk_reward": 3.0,

        # TSLA is high beta → slightly easier TRADE threshold
        "decision_thresholds": {
            "trade": 7.0,
            "watch": 6.0
        }
    }
}


PRESELECTED_TICKERS = {"AMD","MU","NVDA","SNDK","WDC", "SPY", "QQQ", "META", "AAPL", "TSLA"}

