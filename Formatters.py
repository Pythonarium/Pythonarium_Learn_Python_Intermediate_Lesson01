# utils/formatters.py — Reusable formatting helpers


def format_price(amount: float, symbol: str = "$") -> str:
    """Return a currency string rounded to two decimals."""
    return f"{symbol}{amount:,.2f}"


def greet_user(name: str) -> str:
    """Return a clean welcome line."""
    return f"Welcome, {name.strip().title()}!"