from locust import HttpUser, task, constant_pacing

class EventsUser(HttpUser):
    # Remove random wait time → consistent load, less artificial delay
    wait_time = constant_pacing(0.1)  # 100ms between requests

    def on_start(self):
        # Reuse session + headers (reduces overhead)
        self.client.headers.update({
            "Connection": "keep-alive",
            "Accept": "application/json"
        })

    @task
    def view_events(self):
        with self.client.get(
            "/events",
            params={"user": "locust_user"},
            name="/events",
            catch_response=True
        ) as response:
            if response.status_code != 200:
                response.failure("Request failed")
