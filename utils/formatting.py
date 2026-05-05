# utils/formatting.py
def format_currency(amount, currency):
    """
    amount: numeric value
    currency: currency code as string (e.g. "NOK", "USD")
    returns: formatted string with currency and value rounded to 2 decimals
    """
    return f"{currency} {amount:.2f}"