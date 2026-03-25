"""Python client for Numbers API — facts about numbers, dates, math."""
import requests

BASE = "http://numbersapi.com"

class NumbersClient:
    def __init__(self, timeout=10):
        self.timeout = timeout

    def _get(self, path):
        r = requests.get(f"{BASE}/{path}", headers={"Content-Type": "application/json"}, timeout=self.timeout)
        r.raise_for_status()
        return r.text

    def trivia(self, number):
        return self._get(f"{number}/trivia")

    def math(self, number):
        return self._get(f"{number}/math")

    def date(self, month, day):
        return self._get(f"{month}/{day}/date")

    def year(self, year):
        return self._get(f"{year}/year")

    def random(self, type="trivia"):
        return self._get(f"random/{type}")

if __name__ == "__main__":
    c = NumbersClient()
    print(f"42: {c.trivia(42)}")
    print(f"Pi: {c.math(3.14)}")
    print(f"Today: {c.date(3, 25)}")
    print(f"Random: {c.random()}")
