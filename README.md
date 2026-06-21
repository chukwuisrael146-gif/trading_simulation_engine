# Trading Simulation Engine

A command-line stock/asset trading simulator written in Python. Start with a virtual cash balance, buy and sell simulated assets in a fluctuating market, track your portfolio's profit/loss, and check a leaderboard against sample users.

## Features

- **Simulated market** — five tradable assets (`GOLD`, `OIL`, `APPLE`, `TESLA`, `BITCOIN`) with starting prices and available quantities.
- **Dynamic pricing** — prices shift randomly (±20) after every trade, simulating market movement.
- **Random news ticker** — a random headline is shown each time you view the market.
- **Buy / sell assets** — trades are validated against available quantity, owned quantity, and account balance.
- **Average cost tracking** — your portfolio tracks a running average purchase price per asset, used to calculate profit/loss.
- **Transaction history** — every trade gets a short unique ID and is logged in-memory and to `transactions.csv`.
- **Portfolio valuation** — view current holdings, average cost, current price, and per-asset P/L, plus total portfolio value.
- **Leaderboard** — a simple hardcoded leaderboard comparing your username against three sample accounts (Alice, Bob, Charlie).
- **User registration** — register a username/password (with basic strength rules) appended to `users.csv`.
- **Persistent portfolio** — your portfolio is saved to/loaded from `portfolio.json` between runs.

## Requirements

- Python 3.x
- No external dependencies (standard library only: `csv`, `json`, `random`, `uuid`, `datetime`)

## Usage

```bash
python trading_simulator.py
```

You'll see the main menu:

```
=== TRADING SIMULATION ENGINE ===
1. View Market
2. Buy Asset
3. Sell Asset
4. View Portfolio
5. Transaction History
6. Search Asset
7. Portfolio Value
8. Leaderboard
9. Save Portfolio
10. Register User
11. Exit
```

Enter the number, or one of the recognized text aliases (e.g. `view market`, `sell`, `leaderboard`).

Three invalid menu entries in a row will save your portfolio and exit automatically.

### Trading
- **Buy**: enter an asset name and quantity. The trade is blocked if the quantity exceeds what's available or costs more than your balance.
- **Sell**: enter an asset you own and a quantity up to what you currently hold.

Every trade nudges that asset's price randomly and updates `transactions.csv`.

### Registering a user
Prompts for a username and password. The password must be at least 8 characters and include an uppercase letter, a lowercase letter, and a digit. Valid registrations are appended to `users.csv` with a starting balance of 100,000 — note this is just recorded to file and isn't wired into login or trading.

## Data files

| File | Purpose |
|---|---|
| `portfolio.json` | Your current holdings (quantity + average price per asset). Loaded on startup, saved on exit, save, or three failed menu attempts. |
| `transactions.csv` | Append-only log of every buy/sell: timestamp, action, asset, quantity, price. |
| `users.csv` | Append-only log of registered username/password/starting balance. |

All files are created automatically on first write if they don't already exist.

## Known issues / things to be aware of

- **Two menu options are broken by string concatenation**, not tuple membership:
  - Option 2's alias check is `("2", "buy" "buy asset")` — Python concatenates the adjacent string literals into a single `"buybuy asset"`, so typing `buy` or `buy asset` as text won't match; only `2` works.
  - Option 9's alias check is `("9" "save" "save portfolio")` — this isn't even a tuple (missing commas), so it evaluates to one fused string `"9savesave portfolio"`. Typing `9`, `save`, or `save portfolio` as text will all fail to match; only the literal fused string would, which nobody will type. **Saving via menu text currently doesn't work** — only the displayed option `9` should ideally work but doesn't either, since it's checking against that fused string. Worth fixing to `("9", "save", "save portfolio")`.
- **Passwords stored in plaintext** in `users.csv` — fine for a learning project, not something to reuse for real credentials.
- **Registration is decorative** — `register_user()` writes to `users.csv` but there's no login step; the simulation always runs against the single global `balance`/`portfolio`, regardless of any registered user.
- **Leaderboard is static** — `Alice`, `Bob`, and `Charlie` are hardcoded sample values; your own balance/portfolio never appears on it.
- **No price floor besides 1** — `update_market()` clamps prices at a minimum of 1, so an asset can't go negative, but can swing wildly in percentage terms.


