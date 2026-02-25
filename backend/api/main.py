from fastapi import FastAPI
from backend.api.routes.spreads import router as spreads_router
from fastapi.middleware.cors import CORSMiddleware


app = FastAPI()

app.include_router(spreads_router, prefix="/api")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # or ["http://localhost:3000"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def root():
    return {"message": "Hello from a trading engine app"}
