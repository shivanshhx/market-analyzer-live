import requests
import numpy as np


def get_forex_price(currency):
    url = f"https://min-api.cryptocompare.com/data/price?fsym={currency}&tsyms=USD"
    response = requests.get(url)
    data = response.json()
    return data["USD"]



eur_price = get_forex_price("EUR")
gbp_price = get_forex_price("GBP")
jpy_price = get_forex_price("JPY")

print(f"EUR live price: ${eur_price}")
print(f"GBP live price: ${gbp_price}")
print(f"JPY live price: ${jpy_price}")


portfolio = [eur_price, gbp_price, jpy_price]
print(f"\nPortfolio average: ${np.mean(portfolio):.2f}")
print(f"Highest asset: ${np.max(portfolio):.2f}")
print(f"Lowest asset: ${np.min(portfolio):.2f}")