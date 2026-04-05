""" Module which handles the follow features """
# import built-in & third-party modules
from random import randint
from time import sleep

# import exceptions
from selenium.common.exceptions import NoSuchElementException
from selenium.webdriver.common.by import By

# import InstaPy modules
from .util import (
    explicit_wait,
    get_username_from_id,
    is_page_available,
    load_user_id,
    update_activity,
    web_address_navigator,
)
from .xpath import read_xpath


def get_following_status(
    browser, track, username, person, person_id, logger, logfolder
):
    """Verify if you are following the user in the loaded page"""
    pass


def verify_username_by_id(browser, username, person, person_id, logger, logfolder):
    """Check if the given user has changed username after the time of
    followed"""
    pass
