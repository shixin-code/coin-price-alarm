# -*- coding: utf-8 -*-
import os.path
import time
import ccxt
import AlarmConfig
import log
import argparse, sys
import pricealarm_mysql

parser = argparse.ArgumentParser(f'Usage: %s' % sys.argv[-1])
parser.add_argument('--mysql_host', help='mysql host', default='localhost')
parser.add_argument('--mysql_port', help='mysql port', default=3306)
parser.add_argument('--mysql_user', help='mysql user', default='root')
parser.add_argument('--mysql_password', help='mysql passowrd')
parser.add_argument('--mysql_db', help='mysql database', default='handy_service')
args = parser.parse_args()

exchange = ccxt.binance({
    "options": {
        "defaultType": "swap",  # 指定合约市场 (也可以用 'swap' 对应永续合约)
    }
})

btc_ticker = exchange.fetch_ticker(symbol='BTC/USDT')
eth_ticker = exchange.fetch_ticker(symbol="ETH/USDT")
## log.i(f"btc ticker={btc_ticker}")
## log.i(f"eth ticker={eth_ticker}")
latest_prices = {
    "BTC": btc_ticker.get('last', None), 
    "ETH": eth_ticker.get('last', None)
}
log.i(f'latest prices: {latest_prices}')

price_alarm = pricealarm_mysql.PriceAlarm(args.mysql_host, args.mysql_port, 
                                          args.mysql_user, args.mysql_password, args.mysql_db)
price_alarm.check(latest_prices)
