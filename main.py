import time
from datetime import datetime
from typing import Dict

from core import BinanceProvider, BybitProvider, SimpleAnalyzer
from abstract import Price


def main():
    symbols = ["BTC/USDT", "ETH/USDT", "BNB/USDT"]
    
    providers = [
        ("binance", BinanceProvider()),
        ("bybit", BybitProvider()),
    ]
    
    analyzer = SimpleAnalyzer()
    
    print("=" * 70)
    print("КРИПТО АРБИТРАЖ СКАНЕР")
    print("=" * 70)    
    scan_count = 0
    
    try:
        while True:
            scan_count += 1
            print(f"\n--- {datetime.now().strftime('%H:%M:%S')} ---")
            
            all_prices: Dict[str, Dict[str, Price]] = {}
            
            for name, provider in providers:
                prices = provider.get_prices(symbols)
                for symbol, price in prices.items():
                    if symbol not in all_prices:
                        all_prices[symbol] = {}
                    all_prices[symbol][name] = price
            
            print("\nТЕКУЩИЕ ЦЕНЫ:")
            print("-" * 70)
            
            for symbol, exchanges in all_prices.items():
                print(f"\n{symbol}:")
                for ex_name, price in exchanges.items():
                    spread = (price.ask - price.bid) / price.ask * 100
                    print(f"  {ex_name:8} | bid: {price.bid:8.2f} | ask: {price.ask:8.2f} | спред: {spread:.3f}%")
            
            opportunities = analyzer.find_opportunities(all_prices)
            
            print("\nАРБИТРАЖ:")
            print("-" * 70)
            
            if opportunities:
                for opp in opportunities[:3]:
                    print(
                        f"  {opp.symbol}: купить на {opp.buy_exchange} по {opp.buy_price:.2f}, "
                        f"продать на {opp.sell_exchange} по {opp.sell_price:.2f} "
                        f"(+{opp.profit:.3f}%)"
                    )
            else:
                print("  Нет возможностей")
            
            print("\n" + "=" * 70)
            print("Ожидание 10 секунд...")
            time.sleep(10)
            
    except KeyboardInterrupt:
        print("\n\nПрограмма завершена")


if __name__ == "__main__":
    main()