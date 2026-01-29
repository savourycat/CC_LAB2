from locust import HttpUser, task, constant_pacing

class MyEventsUser(HttpUser):
    # Remove random wait time (biggest improvement)
    wait_time = constant_pacing(0.05)  # 50 ms pacing

    def on_start(self):
        # Enable connection reuse & reduce overhead
        self.client.headers.update({
            "Connection": "keep-alive",
            "Accept": "application/json"
        })

    @task
    def view_my_events(self):
        with self.client.get(
            "/my-events",
            params={"user": "locust_user"},
            name="/my-events",
            catch_response=True
        ) as response:
            if response.status_code != 200:
                response.failure(f"Failed: {response.status_code}")
