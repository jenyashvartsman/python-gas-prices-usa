import urllib.request
from src.model import GasPrice, GasPriceError
from src.config import HEADERS, DATA_URL, STATES_NAMES

def get_gas_prices() -> list[GasPrice]:
    print("Fetching gas prices for the US...")
    html = get_html()
    prices_us = get_prices_from_html(html)
    gas_prices_us = convert_prices_to_dataclass(prices_us, "US")

    print("Fetching gas prices for each state...")
    gas_prices_by_state = []
    for state_code in STATES_NAMES.keys():
        html = get_html(state_code)
        prices_for_state = get_prices_from_html(html)
        gas_prices_for_state = convert_prices_to_dataclass(prices_for_state, STATES_NAMES[state_code])
        gas_prices_by_state.append(gas_prices_for_state)

    return [gas_prices_us] + gas_prices_by_state


def get_html(state=None) -> str:
    try:    
        url = DATA_URL
        if state:
            url = f"{DATA_URL}?state={state}"
        req = urllib.request.Request(url, headers=HEADERS)
        with urllib.request.urlopen(req) as response:
            html = response.read().decode('utf-8')
    except Exception as e:
        print(f"Error fetching data: {e}")
        raise e
    
    return html


def get_prices_from_html(html) -> list[str]:
    lines = html.splitlines()
    for line in lines:
        if "Current Avg." in line:
            # extract next 4 lines
            avg_prices = []
            for i in range(1, 5):
                price_line = lines[lines.index(line) + i]
                # extract price from line <td>${price}</td>
                price = price_line.split("$")[-1].split("<")[0].strip()
                avg_prices.append(price)
            return avg_prices
        
    return []


def convert_prices_to_dataclass(gas_prices: list[str], state: str) -> GasPrice:
    try:
        gas_price = GasPrice.from_prices_list(gas_prices, state)
    except GasPriceError as e:
        print(f"Error converting prices to dataclass: {e}")
        raise e
    
    return gas_price
        