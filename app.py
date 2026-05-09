from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from src.model import load_rules
from src.recommender import recommend_items

RULES_DF = None
RULES_PATH = "outputs/train_rules.csv"


@asynccontextmanager
async def lifespan(application: FastAPI):
    global RULES_DF
    try:
        print(f"Loading Apriori rules from {RULES_PATH}...")
        RULES_DF = load_rules(RULES_PATH)
        print(f"Server ready! Loaded {len(RULES_DF)} association rules.")
    except Exception as e:
        print(f"CRITICAL ERROR: Failed to load rules. Did you run main.py first? Error: {e}")
    yield


app = FastAPI(
    title="BasketIQ Recommender API",
    description="An API that suggests groceries based on a user's current shopping cart.",
    version="1.0.0",
    lifespan=lifespan,
)


class CartRequest(BaseModel):
    items: list[str]
    top_n: int = 3


@app.post("/recommend")
def get_recommendations(cart: CartRequest):
    """Accepts a list of items and returns recommended products."""
    if RULES_DF is None or RULES_DF.empty:
        raise HTTPException(status_code=500, detail="Recommender model is offline or empty.")

    if not cart.items:
        return {"cart": [], "recommendations": [], "message": "Cart is empty."}

    try:
        suggestions = recommend_items(cart.items, RULES_DF, top_n=cart.top_n)
        return {"cart": cart.items, "recommendations": suggestions}
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error generating recommendations: {str(e)}")


@app.get("/")
def read_root():
    return {"status": "online", "message": "BasketIQ API is running. Send POST requests to /recommend"}