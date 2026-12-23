import time

import requests

BASE_URL = "https://api.skycast.example/v2"


class SkycastClient:
    def __init__(self, api_key: str, retries: int = 3):
        self.api_key = api_key
        self.retries = retries

    def _get(self, path: str, params: dict) -> dict:
        for attempt in range(self.retries):
            resp = requests.get(
                f"{BASE_URL}{path}",
                params={**params, "key": self.api_key},
                timeout=10,
            )
            if resp.status_code == 429:
                time.sleep(0.1)
                continue
            resp.raise_for_status()
            return resp.json()
        raise RuntimeError("Skycast request failed after retries")

    def current(self, lat: float, lon: float) -> dict:
        return self._get("/current", {"lat": lat, "lon": lon})

    def forecast(self, lat: float, lon: float, days: int = 5) -> dict:
        return self._get("/forecast", {"lat": lat, "lon": lon, "days": days})
