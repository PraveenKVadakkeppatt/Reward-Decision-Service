from datetime import date


daily_cac = {}

def get_key(user_id):
    return f"{user_id}:{date.today()}"

def get_user_cac(user_id):
    key = get_key(user_id)
    return daily_cac.get(key,0)

def add_reward(user_id,amount):
    key = get_key(user_id)
    daily_cac[key] = daily_cac.get(key, 0) + amount