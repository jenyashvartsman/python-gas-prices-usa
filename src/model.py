from dataclasses import dataclass
from typing import Optional

class GasPriceError(Exception):
    pass 


@dataclass
class GasPrice:
    regular: float
    midgrade: float
    premium: float
    diesel: float
    state: str


    @classmethod
    def from_prices_list(cls, prices: list[str], state: str):
        if len(prices) != 4:
            raise GasPriceError(f"Expected 4 prices, got {len(prices)}")
        
        if not all(price.replace(".", "", 1).isdigit() for price in prices):
            raise GasPriceError(f"All prices must be numeric, got {prices}")
        
        regular = float(prices[0])
        midgrade = float(prices[1])
        premium = float(prices[2])
        diesel = float(prices[3])
        
        return cls(regular, midgrade, premium, diesel, state)    