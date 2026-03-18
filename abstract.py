from abc import ABC, abstractmethod
from typing import List, Dict
from dataclasses import dataclass


@dataclass
class Price:
    exchange: str
    symbol: str
    bid: float
    ask: float


@dataclass
class ArbOpportunity:
    symbol: str
    buy_exchange: str
    buy_price: float
    sell_exchange: str
    sell_price: float
    profit: float


class PriceProvider(ABC):
    
    @abstractmethod
    def get_prices(self, symbols: List[str]) -> Dict[str, Price]:
        pass


class Analyzer(ABC):
    
    @abstractmethod
    def find_opportunities(self, all_prices: Dict[str, Dict[str, Price]]) -> List[ArbOpportunity]:
        pass