from fastapi import APIRouter
from requests import request
from app.models.request import RewardRequest
from app.services.reward_engine import calculate_reward
from app.cache.redis_cache import get_cache, set_cache
router = APIRouter()

TTL = 86400

@router.post("/reward/decide")
def reward_decision(request: RewardRequest):
    key = f"idem:{request.txn_id}:{request.user_id}:{request.merchant_id}"
    cached = get_cache(key)
    if cached:
        return cached
    result = calculate_reward(request)
    set_cache(key, result, TTL)
    return result