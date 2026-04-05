# numbersapi-python 🔢

Python client for Numbers API. Fun facts about numbers, dates, math, and years. No API key needed.

## Quick Start

```python
from numbersapi import NumbersClient

client = NumbersClient()

print(client.trivia(42))    # "42 is the answer to life..."
print(client.math(1729))    # "1729 is the Hardy-Ramanujan number..."
print(client.date(3, 14))   # "March 14th is Pi Day..."
print(client.year(1969))    # "1969 is the year humans first walked on the Moon"
print(client.random())      # Random number fact
```

## Methods

| Method | Description | Example |
|--------|-------------|---------|
| `trivia(n)` | Fun fact about a number | `trivia(42)` |
| `math(n)` | Mathematical property | `math(1729)` |
| `date(month, day)` | Historical event on date | `date(7, 4)` |
| `year(y)` | Event from that year | `year(1969)` |
| `random(type)` | Random fact | `random("math")` |

## Use Cases

- Daily fun fact bot (Slack, Discord, Telegram)
- Educational apps for kids
- Loading screen content
- Trivia game generator

## Related Projects

- [dadjoke-python](https://github.com/spinov001-art/dadjoke-python) — Random jokes
- [awesome-no-auth-apis](https://github.com/spinov001-art/awesome-no-auth-apis) — 50+ free APIs

## License

MIT


---

## Need a Custom Tool Built?

I build **production-ready scrapers, APIs, and data tools** — 78+ deployed on Apify, 270+ open-source repos.

📧 **[spinov001@gmail.com](mailto:spinov001@gmail.com)** — **$250 flat rate, 48h delivery.** Describe your project, get a free estimate in 2 hours.

🔧 **[Browse 78+ ready-made tools on Apify →](https://apify.com/knotless_cadence)**

