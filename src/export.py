
from src.model import GasPrice
import os

DIRECTORY = "export"
FILENAME = f"{DIRECTORY}/gas_prices.csv"

def export_gas_prices_to_csv(gas_prices: list[GasPrice]) -> None:
    try:
        if not os.path.exists(DIRECTORY):
            os.makedirs(DIRECTORY)

        with open(FILENAME, "w") as file:
            file.write("State,Regular,Midgrade,Premium,Diesel\n")
            for gas_price in gas_prices:
                file.write(f"{gas_price.state},{gas_price.regular},{gas_price.midgrade},{gas_price.premium},{gas_price.diesel}\n")
    except Exception as e:
        print(f"Error exporting gas prices to CSV: {e}")
        raise e
