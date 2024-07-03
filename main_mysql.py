# -*- coding: utf-8 -*-
import os.path
import time
import ccxt
import AlarmConfig
import log
import NotifySender
import pricealarm_mysql

exchange = ccxt.binance()

btc_ticker = exchange.fetch_ticker(symbol='BTC/USDT')
eth_ticker = exchange.fetch_ticker(symbol="ETH/USDT")
## log.i(f"btc ticker={btc_ticker}")
## log.i(f"eth ticker={eth_ticker}")
latest_prices = {
    "BTC": btc_ticker.get('last', None), 
    "ETH": eth_ticker.get('last', None)
}
log.i(f'latest prices: {latest_prices}')

price_alarm = pricealarm_mysql.PriceAlarm()
price_alarm.check(latest_prices)