# -*- coding: utf-8 -*-
from abc import abstractmethod, ABCMeta 

class PriceAlarm(metaclass=ABCMeta):
    @abstractmethod
    def check(self, latest_price): pass