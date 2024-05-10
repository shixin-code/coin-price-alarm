# -*- coding: utf-8 -*-
import ccxt
import AlarmConfig
import log
import NotifySender

exchange = ccxt.okx()

btc_ticker = exchange.fetch_ticker(symbol='BTC/USDT')
eth_ticker = exchange.fetch_ticker(symbol="ETH/USDT")
log.i(f"btc ticker={btc_ticker}")
log.i(f"eth ticker={eth_ticker}")
latest_prices = {
    "BTC": btc_ticker.get('last', None), 
    "ETH": eth_ticker.get('last', None)
}

for config in AlarmConfig.alarmConfigList:
    is_activated = config.get('isActivated', False)
    if not is_activated:
        continue

    symbol = config.get('symbol').upper()
    latest_price = latest_prices.get(symbol)
    if not latest_price:
        continue

    low_price = config.get('lowPrice')
    high_price = config.get('highPrice')
    if low_price >= latest_price:
        content = f'当前 {symbol} 价格为 {latest_price}，已达到你设置的低价 {low_price}'
    elif high_price < latest_price:
        content = f'当前 {symbol} 价格为 {latest_price}，已达到你设置的高价 {high_price}'
    else:
        continue
    recievers = config.get('recievers')
    if recievers:
        NotifySender.send_notify(content, recievers)

        