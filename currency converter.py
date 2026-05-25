# Currency Converter: Indian Rupees (INR) to Other Countries' Currencies

# Exchange rates (approximate)
exchange_rates = {
    "USD": 0.012,   # United States Dollar
    "AED": 0.044,   # United Arab Emirates Dirham
    "SGD": 0.016,   # Singapore Dollar
    "THB": 0.44,    # Thailand Baht
    "MYR": 0.056,   # Malaysia Ringgit
    "LKR": 3.60,    # Sri Lanka Rupee
    "JPY": 1.88,    # Japan Yen
    "GBP": 0.0094,  # United Kingdom Pound
    "EUR": 0.011,   # France uses Euro
    "AUD": 0.018,   # Australia Dollar
    "MVR": 0.18     # Maldives Rufiyaa
}

# Currency names
currency_names = {
    "USD": "United States Dollar",
    "AED": "UAE Dirham",
    "SGD": "Singapore Dollar",
    "THB": "Thailand Baht",
    "MYR": "Malaysia Ringgit",
    "LKR": "Sri Lankan Rupee",
    "JPY": "Japanese Yen",
    "GBP": "British Pound",
    "EUR": "Euro",
    "AUD": "Australian Dollar",
    "MVR": "Maldives Rufiyaa"
}

print("===== INR Currency Converter =====")

try:
    # Input amount in INR
    inr = float(input("Enter amount in Indian Rupees (INR): "))

    print("\nAvailable Currency Codes:")
    for code in currency_names:
        print(f"{code} - {currency_names[code]}")

    # Input target currency
    target_currency = input("\nEnter target currency code: ").upper()

    # Check if currency exists
    if target_currency in exchange_rates:
        converted_amount = inr * exchange_rates[target_currency]

        print("\n===== Conversion Result =====")
        print(f"{inr:.2f} INR = {converted_amount:.2f} {target_currency}")
        print(f"Currency: {currency_names[target_currency]}")

    else:
        print("Invalid currency code entered.")

except ValueError:
    print("Please enter a valid numeric amount.")
except Exception as e:
    print("An error occurred:", e)
