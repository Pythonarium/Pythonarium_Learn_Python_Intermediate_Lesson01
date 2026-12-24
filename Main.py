# main.py — Entry point importing from utils package
from utils.formatters import format_price, greet_user


def main() -> None:
    print(greet_user("  ada lovelace  "))
    print("Total:", format_price(19.5))
    print("Yearly:", format_price(1250))


if __name__ == "__main__":
    main()