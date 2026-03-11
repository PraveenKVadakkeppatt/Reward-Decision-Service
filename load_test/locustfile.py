from locust import HttpUser, task

class RewardUser(HttpUser):

    @task
    def decide(self):
        self.client.post("/reward/decide", json={
            "txn_id":"TX100",
            "user_id":"U1",
            "merchant_id":"M1",
            "amount":100,
            "txn_type":"PURCHASE",
            "ts":"2026-03-10T10:00:00"
        })