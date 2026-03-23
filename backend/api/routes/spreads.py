from fastapi import  APIRouter
from backend.engine.spreads.scanner import  build_expiry_comparison_for_ticker
from backend.configs.config import PRESELECTED_TICKERS

router = APIRouter()

@router.get("/spreads/{ticker}")
def get_spread(ticker: str):
    result = build_expiry_comparison_for_ticker(ticker)
    if result is not None:
        return result

    return None

@router.get("/spreads")
def get_all_spreads():
    return {
        "tickers" : [
            result
            for t in PRESELECTED_TICKERS
            if (result := build_expiry_comparison_for_ticker(t)) is not None
        ]
    }
