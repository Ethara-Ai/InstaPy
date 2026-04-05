""" Common utilities """
# import built-in & third-party modules
import csv
import datetime
import json
import os
import random
import re
import signal
import sqlite3
import sys
import time
from argparse import ArgumentParser
from contextlib import contextmanager
from math import ceil, cos
from math import degrees as rad2deg
from math import radians
from platform import python_version, system
from random import randint
from subprocess import call
from sys import exit as clean_exit
from tempfile import gettempdir

import emoji
import regex
from bs4 import BeautifulSoup
from emoji.unicode_codes import EMOJI_DATA

# import exceptions
from selenium.common.exceptions import (
    NoSuchElementException,
    StaleElementReferenceException,
    TimeoutException,
    WebDriverException,
)
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as ec
from selenium.webdriver.support.ui import WebDriverWait

from .database_engine import get_database
from .event import Event
from .quota_supervisor import quota_supervisor
from .settings import Settings
from .time_util import sleep, sleep_actual

# import InstaPy modules
from .xpath import read_xpath

default_profile_pic_instagram = [
    "https://instagram.flas1-2.fna.fbcdn.net/vp"
    "/a8539c22ed9fec8e1c43b538b1ebfd1d/5C5A1A7A/t51.2885-19"
    "/11906329_960233084022564_1448528159_a.jpg",
    "https://scontent-yyz1-1.cdninstagram.com/vp"
    "/a8539c22ed9fec8e1c43b538b1ebfd1d/5C5A1A7A/t51.2885-19"
    "/11906329_960233084022564_1448528159_a.jpg",
    "https://instagram.faep12-1.fna.fbcdn.net/vp"
    "/a8539c22ed9fec8e1c43b538b1ebfd1d/5C5A1A7A/t51.2885-19"
    "/11906329_960233084022564_1448528159_a.jpg",
    "https://instagram.fbts2-1.fna.fbcdn.net/vp"
    "/a8539c22ed9fec8e1c43b538b1ebfd1d/5C5A1A7A/t51.2885-19"
    "/11906329_960233084022564_1448528159_a.jpg",
    "https://scontent-mia3-1.cdninstagram.com/vp"
    "/a8539c22ed9fec8e1c43b538b1ebfd1d/5C5A1A7A/t51.2885-19"
    "/11906329_960233084022564_1448528159_a.jpg",
]

next_screenshot = 1


def is_private_profile(browser, logger, following=True):
    """
    Verify if account is Private

    :param browser: The selenium webdriver instance
    :param logger: the logger instance
    :param following: Not accessed
    :return: None if profile cannot be verified
    """
    pass


# Evaluate a mandatory words list against a text
def evaluate_mandatory_words(text, mandatory_words_list, level=0):
    pass


def validate_username(
    browser,
    username_or_link,
    own_username,
    ignore_users,
    blacklist,
    potency_ratio,
    delimit_by_numbers,
    max_followers,
    max_following,
    min_followers,
    min_following,
    min_posts,
    max_posts,
    skip_private,
    skip_private_percentage,
    skip_public,
    skip_public_percentage,
    skip_no_profile_pic,
    skip_no_profile_pic_percentage,
    skip_business,
    skip_non_business,
    skip_business_percentage,
    skip_business_categories,
    dont_skip_business_categories,
    skip_bio_keyword,
    mandatory_bio_keywords,
    logger,
    logfolder,
):
    """Check if we can interact with the user"""
    pass


def getUserData(
    query,
    browser,
    basequery="no-longer-needed",
):
    pass


def getMediaData(
    query,
    browser,
):
    pass


def update_activity(
    browser=None, action="server_calls", state=None, logfolder=None, logger=None
):
    """
    1. Record every Instagram server call (page load, content load, likes,
    comments, follows, unfollow)
    2. Take rotative screenshots
    3. update connection state and record to .json file
    """
    pass


def add_user_to_blacklist(username, campaign, action, logger, logfolder):
    pass


def get_active_users(browser, username, posts, boundary, logger):
    """Returns a list with usernames who liked the latest n posts"""
    pass


def delete_line_from_file(filepath, userToDelete, logger):
    """Remove user's record from the followed pool file after unfollowing"""
    pass


def scroll_bottom(browser, element, range_int):
    # put a limit to the scrolling
    pass


def scroll_down(browser, y: int = 50):
    """
    Scroll down the page by 50 pixels

    This is intended mainly for accept_follow_requests(), since user could
    have several request to be accepted. By default only 10 users are shown,
    but InstaPy user could requested to accept more than 10.

    :param y: number of pixels to be moved
    """
    pass


def click_element(browser, element, tryNum=0):
    """
    There are three (maybe more) different ways to "click" an element/button.
    1. element.click()
    2. element.send_keys("\n")
    3. browser.execute_script("document.getElementsByClassName('" +
    element.get_attribute("class") + "')[0].click()")

    I'm guessing all three have their advantages/disadvantages
    Before committing over this code, you MUST justify your change
    and potentially adding an 'if' statement that applies to your
    specific case. See the following issue for more details
    https://github.com/timgrossmann/InstaPy/issues/1232

    explanation of the following recursive function:
      we will attempt to click the element given, if an error is thrown
      we know something is wrong (element not in view, element doesn't
      exist, ...). on each attempt try and move the screen around in
      various ways. if all else fails, programmically click the button
      using `execute_script` in the browser.
    """
    pass


def format_number(number):
    """
    Format number. Remove the unused comma. Replace the concatenation with
    relevant zeros. Remove the dot.

    :param number: str

    :return: int
    """
    pass


def username_url_to_username(username_url):
    pass


def get_number_of_posts(browser):
    """Get the number of posts from the profile screen"""
    pass


def get_relationship_counts(browser, username, logger):
    """Gets the followers & following counts of a given user"""
    pass


def web_address_navigator(browser, link):
    """Checks and compares current URL of web page and the URL to be
    navigated and if it is different, it does navigate"""
    pass


@contextmanager
def interruption_handler(
    threaded=False,
    SIG_type=signal.SIGINT,
    handler=signal.SIG_IGN,
    notify=None,
    logger=None,
):
    """Handles external interrupt, usually initiated by the user like
    KeyboardInterrupt with CTRL+C"""
    pass


def highlight_print(
    username=None, message=None, priority=None, level=None, logger=None
):
    """Print headers in a highlighted style"""
    pass


def remove_duplicates(container, keep_order, logger):
    """Remove duplicates from all kinds of data types easily"""
    pass


def dump_record_activity(profile_name, logger, logfolder):
    """Dump the record activity data to a local human-readable JSON"""
    pass


def ping_server(host, logger):
    """
    Return True if host (str) responds to a ping request.
    Remember that a host may not respond to a ping (ICMP) request even if
    the host name is valid.
    """
    pass


def emergency_exit(browser, username, logger):
    """Raise emergency if the is no connection to server OR if user is not
    logged in"""
    pass


def load_user_id(username, person, logger, logfolder):
    """Load the user ID at request from local records"""
    pass


def check_authorization(browser, username, method, logger, notify=True):
    """Check if user is NOW logged in"""
    pass


def get_username(browser, track, logger):
    """Get the username of a user from the loaded profile page"""
    pass


def find_user_id(browser, track, username, logger):
    """Find the user ID from the loaded page"""
    pass


@contextmanager
def new_tab(browser):
    """USE once a host tab must remain untouched and yet needs extra data-
    get from guest tab"""
    pass


def explicit_wait(browser, track, ec_params, logger, timeout=35, notify=True):
    """
    Explicitly wait until expected condition validates

    :param browser: webdriver instance
    :param track: short name of the expected condition
    :param ec_params: expected condition specific parameters - [param1, param2]
    :param logger: the logger instance
    """
    pass


def get_current_url(browser):
    """Get URL of the loaded webpage"""
    pass


def get_username_from_id(browser, user_id, logger):
    """Convert user ID to username"""
    pass


def is_page_available(browser, logger):
    """Check if the page is available and valid"""
    pass


@contextmanager
def smart_run(session, threaded=False):
    pass


def reload_webpage(browser):
    """Reload the current webpage"""
    pass


def get_page_title(browser, logger):
    """Get the title of the webpage"""
    pass


def click_visibly(browser, element):
    """Click as the element become visible"""
    pass


def get_action_delay(action):
    """Get the delay time to sleep after doing actions"""
    pass


def deform_emojis(text):
    """Convert unicode emojis into their text form"""
    pass


def extract_text_from_element(elem):
    """
    As an element is valid and contains text, extract it and return
    Added filter to words that has spaces between them, they for sure are not valid username
    Error looks like: "User: 'NOVEMBER 5'  |> followers: unknown  |> following: unknown  |> relationship ratio: unknown"
                       ^^^^^^^^^^^^^^^^^
    """
    pass


def truncate_float(number, precision, round=False):
    """Truncate (shorten) a floating point value at given precision"""
    pass


def get_time_until_next_month():
    """Get total seconds remaining until the next month"""
    pass


def remove_extra_spaces(text):
    """Find and remove redundant spaces more than 1 in text"""
    pass


def has_any_letters(text):
    """Check if the text has any letters in it"""
    pass


def save_account_progress(browser, username, logger):
    """
    Check account current progress and update database

    Args:
        :browser: web driver
        :username: Account to be updated
        :logger: library to log actions
    """
    pass


def get_epoch_time_diff(time_stamp, logger):
    pass


def is_follow_me(browser, person=None):
    # navigate to profile page if not already in it
    pass


def get_users_from_dialog(old_data, dialog, logger):
    """
    Prepared to work specially with the dynamic data load in the 'Likes'
    dialog box
    """
    pass


def progress_tracker(current_value, highest_value, initial_time, logger):
    """Provide a progress tracker to keep value updated until finishes"""
    pass


def close_dialog_box(browser):
    """Click on the close button spec. in the 'Likes' dialog box"""
    pass


def parse_cli_args():
    """Parse arguments passed by command line interface"""
    pass


def get_cord_location(browser, location):
    pass


def get_bounding_box(
    latitude_in_degrees, longitude_in_degrees, half_side_in_miles, logger
):
    pass


def take_rotative_screenshot(browser, logfolder):
    """
    Make a sequence of screenshots, based on hour:min:secs
    """
    pass


def get_query_hash(browser, logger, edge_followed_by):
    """
    Load Instagram JS file and find query hash code

    :param browser: webdriver instance
    :param logger: the logger instance
    :param edge_followed_by: query hash flag, edge_followed_by or edge_follow
    :return: query hash
    """
    pass


def file_handling(file):
    """Extracts text file's elements"""
    pass


class CustomizedArgumentParser(ArgumentParser):
    """
     Subclass ArgumentParser in order to turn off
    the abbreviation matching on older pythons.

    `allow_abbrev` parameter was added by Python 3.5 to do it.
    Thanks to @paul.j3 - https://bugs.python.org/msg204678 for this solution.
    """

    def _get_option_tuples(self, option_string):
        """
         Default of this method searches through all possible prefixes
        of the option string and all actions in the parser for possible
        interpretations.

        To view the original source of this method, running,
        ```
        import inspect; import argparse; inspect.getsourcefile(argparse)
        ```
        will give the location of the 'argparse.py' file that have this method.
        """
        pass


def get_additional_data(browser):
    """
    Get additional data object from page source
    Idea and Code by alokkumarsbg

    :param browser: The selenium webdriver instance
    :return additional_data: Json data from window.__additionalData extracted from page source
    """
    pass


def get_shared_data(browser):
    """
    Get shared data object from page source
    Code by schealex

    :param browser: The selenium webdriver instance
    :return shared_data: Json data from window._sharedData extracted from page source
    """
    pass
