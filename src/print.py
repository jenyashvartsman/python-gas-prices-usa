from src.model import GasPrice

STATE_BUFFER = 20
PRICE_BUFFER = 15

def print_gas_prices(gas_prices: list[GasPrice]) -> None:
    #print as a table with columns: State, Regular, Midgrade, Premium, Diesel
    print(f"{'State':<{STATE_BUFFER}} {'Regular':<{PRICE_BUFFER}} {'Midgrade':<{PRICE_BUFFER}} {'Premium':<{PRICE_BUFFER}} {'Diesel':<{PRICE_BUFFER}}")
    print("-" * (STATE_BUFFER + 4 * PRICE_BUFFER))
    for gas_price in gas_prices:
        print(f"{gas_price.state:<{STATE_BUFFER}} ${gas_price.regular:<{PRICE_BUFFER}.2f} ${gas_price.midgrade:<{PRICE_BUFFER}.2f} ${gas_price.premium:<{PRICE_BUFFER}.2f} ${gas_price.diesel:<{PRICE_BUFFER}.2f}")
        print("-" * (STATE_BUFFER + 4 * PRICE_BUFFER))
