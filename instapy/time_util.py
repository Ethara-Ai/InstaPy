"""Helper module to handle time related stuff"""
from time import sleep as original_sleep
from datetime import datetime
from random import gauss
from random import uniform

# Amount of variance to be introduced
# i.e. random time will be in the range: TIME +/- STDEV %
STDEV = 0.5
sleep_percentage = 1
sleep_percentage = sleep_percentage * uniform(0.9, 1.1)


def randomize_time(mean):
    pass


def set_sleep_percentage(percentage):
    pass


def sleep(t, custom_percentage=None):
    pass


def sleep_actual(t):
    pass


def get_time(labels):
    """To get a use out of this helpful function
    catch in the same order of passed parameters"""
    pass
