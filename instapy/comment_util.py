# -*- coding: utf-8 -*-
""" Module which handles the commenting features """
# import built-in & third-party modules
import random

import emoji

# import exceptions
from selenium.common.exceptions import (
    InvalidElementStateException,
    NoSuchElementException,
    WebDriverException,
)
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys

from .event import Event
from .quota_supervisor import quota_supervisor

# import InstaPy modules
from .time_util import sleep
from .util import (
    add_user_to_blacklist,
    click_element,
    evaluate_mandatory_words,
    explicit_wait,
    get_action_delay,
    getMediaData,
    update_activity,
    web_address_navigator,
)
from .xpath import read_xpath


def get_comment_input(browser):
    pass


def open_comment_section(browser, logger):
    pass


def comment_image(browser, username, comments, blacklist, logger, logfolder):
    """Checks if it should comment on the image"""
    pass


def verify_commenting(browser, maximum, minimum, logger):
    """
     Get the amount of existing existing comments and
    compare it against maximum & minimum values defined by user
    """
    pass


def verify_mandatory_words(
    mand_words,
    comments,
    browser,
    logger,
):
    pass


def get_comments_on_post(
    browser, owner, poster, amount, post_link, ignore_users, randomize, logger
):
    """Fetch comments data on posts"""
    pass


def is_commenting_enabled(browser, logger):
    """Find out if commenting on the post is enabled"""
    pass


def get_comments_count(browser, logger):
    """Get the number of total comments in the post"""
    pass


def verify_commented_image(browser, link, owner, logger):
    """Fetch comments data on posts to determine if already commented"""
    pass


def process_comments(
    comments,
    clarifai_comments,
    delimit_commenting,
    max_comments,
    min_comments,
    comments_mandatory_words,
    owner,
    user_name,
    blacklist,
    browser,
    link,
    logger,
    logfolder,
    publish=True,
):

    # comments
    pass
