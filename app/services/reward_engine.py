import yaml
import uuid
from app.services.persona_service import get_persona


with open("app/config/policy.yaml") as f:
    policy = yaml.safe_load(f)


def calculate_reward(request):
    persona = get_persona(request.user_id)
    xp_per_rupee = policy["xp_per_rupee"]
    multiplier = policy["persona_multiplier"][persona]
    max_xp = policy["max_xp_per_txn"]
    xp = min(request.amount * xp_per_rupee * multiplier,max_xp)

    result = {
       "decision_id": str(uuid.uuid4()),
       "policy_version": policy["policy_version"],
       "reward_type": "XP",
       "reward_value": 0,
       "xp": int(xp),
       "reason_codes": ["XP_MODE"],
       "meta": {"persona": persona}

    }

    return result

