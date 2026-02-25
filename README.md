The Correct Decision Hierarchy (Final)
Your engine should always follow this order:
1. Hard Safety Rules (binary)
- OTM too small → SKIP
- R/R too high → SKIP
- Liquidity too low → SKIP
- Earnings too close → SKIP
  If any of these fail → STOP.
2. If all safety rules pass → TRADE
   Regardless of overall_score.
3. overall_score is only for ranking
- best expiry
- best ticker
- best week
- best spread
  But never for skip/approve.

-- docker
    version: "3.9"
    
    services:
    backend:
    build: ./backend
    ports:
    - "8000:8000"
    
    ui:
    build: ./ui
    ports:
    - "3000:3000"
    environment:
      - NEXT_PUBLIC_API_URL=http://backend:8000
--docker build

docker-compose up --build
