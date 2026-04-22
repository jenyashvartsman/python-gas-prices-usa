from src.scrapper import get_gas_prices
from src.print import print_gas_prices
from src.export import export_gas_prices_to_csv

if __name__ == "__main__":
    gas_prices = get_gas_prices()

    print("\nHow would you like to see the gas prices?")
    print("1. Print to console")
    print("2. Save to file")
    choice = input("Enter your choice (1 or 2): ")
    if choice == "1":
        print_gas_prices(gas_prices)
    elif choice == "2":
        export_gas_prices_to_csv(gas_prices)

    print("Done!")