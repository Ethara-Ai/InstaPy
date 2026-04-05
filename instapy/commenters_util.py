"""Methods to extract the data for the given usernames profile"""
# code created by modification of original code copied from
# https://github.com/timgrossmann/instagram-profilecrawl/blob/master/util/extractor.py
# import built-in & third-party modules
import collections
import random
import time
from datetime import datetime, timedelta
from operator import itemgetter
from time import sleep

# import exceptions
from selenium.common.exceptions import (
    NoSuchElementException,
    StaleElementReferenceException,
)
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

# import InstaPy modules
from .util import (
    click_element,
    close_dialog_box,
    get_number_of_posts,
    get_users_from_dialog,
    progress_tracker,
    scroll_bottom,
    update_activity,
    username_url_to_username,
    web_address_navigator,
)
from .xpath import read_xpath


def check_exists_by_xpath(browser, xpath):
    pass


def remove_duplicates_preserving_order(seq):
    pass


def extract_post_info(browser, logger):
    """Get the information from the current post"""
    pass


def extract_information(browser, username, daysold, max_pic, logger):
    """Get all the information for the given username"""
    pass


def users_liked(browser, photo_url, amount=100, logger=None):
    pass


def likers_from_photo(browser, amount=20, logger=None):
    """Get the list of users from the 'Likes' dialog of a photo"""
    pass


def get_photo_urls_from_profile(
    browser, username, links_to_return_amount=1, randomize=True, logger=None
):
    # try:
    # input can be both username or user profile url
    pass
