# -*- coding: utf-8 -*-
import os.path
import time
import json
import pricealarm
import log
import NotifySender

class PriceAlarm(pricealarm.PriceAlarm):
    def check(self, symbol_latest_price_dict):
        config_dict = self._load_config()
        for path in config_dict:
            config = config_dict.get(path)
            if self._check_price_with_config(symbol_latest_price_dict, config=config):
                self._save_config(path, config)


    def _load_config(self):
        user_configs_dict = {} 
        config_root_dir = os.path.join(os.path.dirname(__file__), 'config')
        for name in os.listdir(config_root_dir):
            ## 遍历文件夹，每个文件夹分配给一个用户配置
            path = os.path.join(config_root_dir, name)
            if os.path.isdir(path):
                ## 遍历文件夹下的配置文件
                configs = {} 
                for filename in os.listdir(path):
                    filepath = os.path.join(path, filename)
                    if os.path.isfile(filepath):
                        with open(filepath, 'r') as f:
                            config = json.loads(f.read())
                            user_configs_dict[filepath] = config
        return user_configs_dict

    def _save_config(self, path, config_list):
        with open(path, 'w') as f:
            f.write(json.dumps(config_list, ensure_ascii=False, indent=4))

    def _check_price_with_config(self, symbol_latest_price_dict, config):
        alarmed = False
        recievers = config.get('recievers', None)
        symbol_config_dict = config.get('alarmConfigs')
        for symbol in symbol_config_dict:
            if symbol not in symbol_latest_price_dict:
                log.w(f'not include symbol {symbol}\'s latest price!')
                continue
            alarm_message_list = [] 
            latest_price = symbol_latest_price_dict.get(symbol)
            symbol_config_list = symbol_config_dict.get(symbol)
            for alarm_config in symbol_config_list:
                if not alarm_config.get('isActivated', True):
                    continue
                low_price = alarm_config.get('lowPrice', None)
                high_price = alarm_config.get('highPrice', None)
                if low_price and low_price >= latest_price:
                    msg = f'{symbol.upper()} 最新价格为 {latest_price}，已达到你设置的低价 {low_price}'
                elif high_price and high_price <= latest_price:
                    msg = f'{symbol.upper()} 最新价格为 {latest_price}，已达到你设置的高价 {high_price}'
                else:
                    continue
                alarm_message_list.append(msg)
                alarm_config['isActivated'] = False
                alarm_config['alarmTime'] = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime()) 
                alarmed = True
            if recievers and len(alarm_message_list) > 0:
                subject = f'{symbol.upper()}价格告警'
                content = '\n'.join(alarm_message_list)
                NotifySender.send_notify(subject, content, recievers)
        return alarmed
