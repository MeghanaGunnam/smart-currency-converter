import requests

def convert_currency(amount, from_currency, to_currency):
    url = f"https://api.frankfurter.app/latest?amount={amount}&from={from_currency}&to={to_currency}"
    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()
        converted_amount = data["rates"][to_currency]
        print(f"{amount} {from_currency} = {converted_amount} {to_currency}")
    else:
        print("Error fetching exchange rates. Please try again.")

if __name__ == "__main__":
    print("💱 Smart Currency Converter 💱")
    amount = float(input("Enter amount: "))
    from_currency = input("From currency (e.g., USD, INR): ").upper()
    to_currency = input("To currency (e.g., EUR, JPY): ").upper()
    
    convert_currency(amount, from_currency, to_currency)
