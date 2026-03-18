import requests
from typing import List, Dict
from abstract import Price, ArbOpportunity, PriceProvider, Analyzer


class BinanceProvider(PriceProvider):
    """Класс для получения цен с Binance"""
    
    def get_prices(self, symbols: List[str]) -> Dict[str, Price]:
        result = {}
        
        for symbol in symbols:
            try:
                url = "https://api.binance.com/api/v3/ticker/bookTicker"
                params = {"symbol": symbol.replace("/", "")}
                resp = requests.get(url, params=params, timeout=3)
                data = resp.json()
                
                result[symbol] = Price(
                    exchange="binance",
                    symbol=symbol,
                    bid=float(data['bidPrice']),
                    ask=float(data['askPrice'])
                )
            except:
                continue
                
        return result


class BybitProvider(PriceProvider):
    """Класс для получения цен с Bybit"""
    
    def get_prices(self, symbols: List[str]) -> Dict[str, Price]:
        result = {}
        
        for symbol in symbols:
            try:
                url = "https://api.bybit.com/v5/market/tickers"
                params = {"category": "spot", "symbol": symbol.replace("/", "")}
                resp = requests.get(url, params=params, timeout=3)
                data = resp.json()
                ticker = data['result']['list'][0]
                
                result[symbol] = Price(
                    exchange="bybit",
                    symbol=symbol,
                    bid=float(ticker['bid1Price']),
                    ask=float(ticker['ask1Price'])
                )
            except:
                continue
                
        return result


class SimpleAnalyzer(Analyzer):
    """Ищет простой арбитраж"""
    
    def find_opportunities(self, all_prices: Dict[str, Dict[str, Price]]) -> List[ArbOpportunity]:
        opportunities = []
        
        for symbol, exchanges in all_prices.items():
            if len(exchanges) < 2:
                continue
            
            best_buy = None
            best_sell = None
            
            for exchange, price in exchanges.items():
                if best_buy is None or price.ask < best_buy.ask:
                    best_buy = price
                if best_sell is None or price.bid > best_sell.bid:
                    best_sell = price
            
            if best_buy and best_sell and best_buy.exchange != best_sell.exchange:
                profit = (best_sell.bid - best_buy.ask) / best_buy.ask * 100
                
                if profit > 0.1:
                    opportunities.append(ArbOpportunity(
                        symbol=symbol,
                        buy_exchange=best_buy.exchange,
                        buy_price=best_buy.ask,
                        sell_exchange=best_sell.exchange,
                        sell_price=best_sell.bid,
                        profit=profit
                    ))
        
        opportunities.sort(key=lambda x: x.profit, reverse=True)
        return opportunities