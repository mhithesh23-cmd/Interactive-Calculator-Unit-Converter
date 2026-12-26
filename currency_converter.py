"""Currency conversion using the free Frankfurter exchange-rate API.

Rates are fetched at runtime. An internet connection is required.
API documentation: https://www.frankfurter.app/docs/
"""
import requests

API_URL = "https://api.frankfurter.app/latest"
COMMON_CURRENCIES = ["INR", "USD", "EUR", "GBP", "JPY", "CAD", "AUD", "SGD"]


def convert_currency(amount, from_currency, to_currency):
    from_currency = from_currency.upper().strip()
    to_currency = to_currency.upper().strip()

    if amount < 0:
        raise ValueError("Amount cannot be negative.")
    if from_currency == to_currency:
        return amount, 1.0

    response = requests.get(
        API_URL,
        params={"from": from_currency, "to": to_currency},
        timeout=10,
    )
    response.raise_for_status()
    data = response.json()

    if to_currency not in data.get("rates", {}):
        raise ValueError("The API did not return a rate for that currency pair.")

    rate = float(data["rates"][to_currency])
    return amount * rate, rate


def run_currency_converter():
    print("\n--- Currency Converter ---")
    print("Common currency codes:", ", ".join(COMMON_CURRENCIES))
    try:
        amount = float(input("Amount: "))
        source = input("From currency (e.g. USD): ")
        target = input("To currency (e.g. INR): ")
        result, rate = convert_currency(amount, source, target)
        print(f"\n{amount:.2f} {source.upper()} = {result:.2f} {target.upper()}")
        print(f"Exchange rate: 1 {source.upper()} = {rate:.6f} {target.upper()}")
        print("Note: Rates are indicative and may differ from bank/provider rates.")
    except ValueError as error:
        print(f"Input/conversion error: {error}")
    except requests.RequestException as error:
        print(f"Could not retrieve live rates. Check your internet connection and currency codes. Details: {error}")
