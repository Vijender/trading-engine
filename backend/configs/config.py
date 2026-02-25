
TICKER_RULES = {
    "MU": {
        "weeks_out": [1,2,3,4,5],
        "min_otm_percent": 10,
        "max_risk_reward": 3.0
    },
    "NVDA": {
        "weeks_out": [1,2,3,4,5],
        "min_otm_percent": 8,
        "max_risk_reward": 3.0
    },
    "AMD": {
        "weeks_out": [1,2,3,4],
        "min_otm_percent": 9,
        "max_risk_reward": 3.0
    },
    "SPY": {
        "weeks_out": [2,3,4,5,6,7],
        "min_otm_percent": 5,
        "max_risk_reward": 2.5
    },
    "QQQ": {
        "weeks_out": [2,3,4,5,6,7],
        "min_otm_percent": 6,
        "max_risk_reward": 2.5
    },
    "SNDK": {
        "weeks_out": [1,2,3,4,5],
        "min_otm_percent": 6,
        "max_risk_reward": 2.5
    }
}

GLOBAL_RULES = {
    "min_iv_rank": 20,
    "min_days_to_earnings": 10,
    "max_risk_reward": 3.0,  # max_loss <= 3* max_gain
    "max_ticker_positions": 2,
    "target_profit_pct": 0.5 # 50%
}
PRESELECTED_TICKERS = {"AMD","MU","NVDA","SPY","QQQ","SNDK"}
weeks_out = [1, 2, 3, 4, 5, 6]


