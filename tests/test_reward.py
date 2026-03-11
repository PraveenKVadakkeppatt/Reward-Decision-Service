from app.services.reward_engine import calculate_reward

class DummyRequest:

    user_id = "U1"
    amount = 100


def test_xp():

    req = DummyRequest()

    result = calculate_reward(req)

    assert result["xp"] > 0