# -*- coding: utf-8 -*-
import os.path
import time
import ccxt
import AlarmConfig
import log
import NotifySender
import pricealarmv2

exchange = ccxt.binance()

btc_ticker = exchange.fetch_ticker(symbol='BTC/USDT')
eth_ticker = exchange.fetch_ticker(symbol="ETH/USDT")
## log.i(f"btc ticker={btc_ticker}")
## log.i(f"eth ticker={eth_ticker}")
latest_prices = {
    "btc": btc_ticker.get('last', None), 
    "eth": eth_ticker.get('last', None)
}
log.i(f'latest prices: {latest_prices}')

price_alarm = pricealarmv2.PriceAlarm()
price_alarm.check(latest_prices)

'''
config_list = AlarmConfig.load_config()

if len(config_list) > 0:
    for config in config_list:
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
            subject = f'{symbol}价格告警'
            NotifySender.send_notify(subject, content, recievers)
        config['isActivated'] = False
        config['alarmTime'] = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime()) 

    AlarmConfig.save_config(config_list)    
'''

        
