from fastapi import  APIRouter
from backend.engine.spreads.expiry_analysis import  build_expiry_comparison_for_ticker
from backend.configs.config import PRESELECTED_TICKERS

router = APIRouter()

@router.get("/spreads/{ticker}")
def get_spread(ticker: str):
    return build_expiry_comparison_for_ticker(ticker)

@router.get("/spreads")
def get_all_spreads():
    return {
        "tickers" : [
            build_expiry_comparison_for_ticker(t)
            for t in PRESELECTED_TICKERS
        ]
    }
