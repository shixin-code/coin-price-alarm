# -*- coding: utf-8 -*-
import os.path
import json

config_file_path = os.path.join(os.path.dirname(__file__), 'alarm_config.json')

def load_config():
    config_list = []
    if os.path.exists(config_file_path):
        with open(config_file_path, 'r') as f:
            data = f.read()
            config_list = json.loads(data)
    return config_list

def save_config(config_list):
    print('save ', config_list)
    with open(config_file_path, 'w') as f:
        f.write(json.dumps(config_list, ensure_ascii=False, indent=4))


