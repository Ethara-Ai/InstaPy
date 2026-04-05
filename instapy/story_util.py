# import built-in & third-party modules
import math
import time
from random import randint

import requests

# import exceptions
from selenium.common.exceptions import NoSuchElementException, WebDriverException
from selenium.webdriver.common.by import By

from .settings import Settings

# import InstaPy modules
from .util import (
    click_element,
    get_action_delay,
    update_activity,
    web_address_navigator,
)
from .xpath import read_xpath


def get_story_data(browser, elem, action_type, logger, simulate=False):
    """
    get the JSON data from the graphql URL
    output the amount of segments we can watch
    """
    pass


def watch_story(browser, elem, logger, action_type, simulate=False):
    """
    Load Stories, and watch it until there is no more stores
    to watch for the related element
    """
    pass
