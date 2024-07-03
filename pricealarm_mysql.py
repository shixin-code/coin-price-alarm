# -*- coding: utf-8 -*-
import os.path
import json
import pricealarm
import log
import NotifySender
import pymysql
from operator import itemgetter
from itertools import groupby
from datetime import datetime

class PriceAlarm(pricealarm.PriceAlarm):
    def __init__(self):
        self.db = pymysql.connect(host='localhost', port=3307, user='handy_write', password='LOv39J8BHoBUs2b', database='handy-service')
        self.cursor = self.db.cursor(pymysql.cursors.DictCursor)

    def check(self, symbol_latest_price_dict):
        config_list = self._load_config()
        if len(config_list) <= 0:
            return
        all_alarmed_config_list = []
        ## 按用户分组
        for uid, items in groupby(config_list, key=itemgetter('user_id')):
            # log.i('%s: %s' %(user_id, list(items)))
            alarmed_config_list = self._check_price_with_user_config(symbol_latest_price_dict, uid, list(items))
            if alarmed_config_list != None and len(alarmed_config_list) > 0:
                all_alarmed_config_list.extend(alarmed_config_list)
        self._save_config(all_alarmed_config_list)


    def _load_config(self):
        self.cursor.execute("SELECT * FROM coin_price_alarm WHERE enable=1 AND (alarmed_count IS NULL OR alarm_count > alarmed_count) ORDER BY user_id")
        config_list= self.cursor.fetchall()
        # log.i("coin price alarm config list: %s" % config_list)

        return config_list 

    def _save_config(self, config_list):
        # log.d('save config: %s' % config_list)
        update_sql = 'UPDATE coin_price_alarm SET alarmed_count=%s, alarm_time=%s WHERE id=%s'
        cursor = self.db.cursor()
        cursor.executemany(update_sql, [(config['alarmed_count'], config['alarm_time'].strftime('%Y-%m-%d %H:%M:%S'), config['id']) for config in config_list])
        self.db.commit()


    def _check_price_with_user_config(self, symbol_latest_price_dict, uid, config_list):
        if uid is None:
            return

        self.cursor.execute("SELECT * FROM e_upms_user WHERE id=%d" % uid)
        user = self.cursor.fetchone()
        email = user.get('email')
        if email is None:
            log.w('user %d.%s have no email' % (uid, user.get('name')))
            return

        alarm_config_list = []
        alarm_message_list = []
        for config in config_list:
            # log.d('check price config: %s' % config)
            symbol = config.get('symbol')
            direction = config.get('direction')
            price = config.get('price')
            latest_price = symbol_latest_price_dict.get(symbol)
            if direction == 1 and latest_price >= price:
                msg = f'{symbol.upper()} 最新价格为 {latest_price}，已达到你设置的高价 {price}'
            elif direction == 0 and latest_price <= price:
                msg = f'{symbol.upper()} 最新价格为 {latest_price}，已达到你设置的低价 {price}'
            else:
                continue
            alarm_message_list.append(msg)
            alarmed_count = config.get('alarmed_count')
            config['alarmed_count'] = 1 if alarmed_count == None else (alarmed_count + 1)
            config['alarm_time'] = datetime.now()
            alarm_config_list.append(config)

        if len(alarm_message_list) > 0:
            subject = f'数字货币价格告警'
            content = '\n'.join(alarm_message_list)
            NotifySender.send_email_list(subject, content, [email])
            # log.i('触发价格告警 %s: %s' % (email, content))

        return alarm_config_list
