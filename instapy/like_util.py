""" Module that handles the like features """
# import built-in & third-party modules
import random
import re
from re import findall

# import exceptions
from selenium.common.exceptions import (
    NoSuchElementException,
    StaleElementReferenceException,
    WebDriverException,
)
from selenium.webdriver.common.by import By

# import InstaPy modules
from .comment_util import open_comment_section
from .constants import (
    MEDIA_ALL_TYPES,
    MEDIA_CAROUSEL,
    MEDIA_IGTV,
    MEDIA_PHOTO,
    MEDIA_VIDEO,
)
from .event import Event
from .follow_util import get_following_status
from .quota_supervisor import quota_supervisor
from .time_util import sleep
from .util import (
    add_user_to_blacklist,
    click_element,
    evaluate_mandatory_words,
    explicit_wait,
    extract_text_from_element,
    format_number,
    get_action_delay,
    get_additional_data,
    get_number_of_posts,
    is_page_available,
    is_private_profile,
    update_activity,
    web_address_navigator,
)
from .xpath import read_xpath


def get_links_from_feed(browser, amount, num_of_search, logger):
    """Fetches random number of links from feed and returns a list of links"""
    pass


def get_main_element(browser, link_elems, skip_top_posts):
    pass


def get_links_for_location(
    browser, location, amount, logger, media=None, skip_top_posts=True
):
    """
    Fetches the number of links specified by amount and returns a list of links
    """
    pass


def get_links_for_tag(browser, tag, amount, skip_top_posts, randomize, media, logger):
    """
    Fetches the number of links specified by amount and returns a list of links
    """
    pass


def get_links_for_username(
    browser,
    username,
    person,
    amount,
    logger,
    logfolder,
    randomize=False,
    media=None,
    taggedImages=False,
):
    """
    Fetches the number of links specified by amount and returns a list of links
    """
    pass


def get_media_edge_comment_string(media):
    """AB test (Issue 3712) alters the string for media edge, this resolves it"""
    pass


def check_link(
    browser,
    post_link,
    dont_like,
    mandatory_words,
    mandatory_language,
    mandatory_character,
    is_mandatory_character,
    check_character_set,
    ignore_if_contains,
    logger,
):
    """
    Check the given link if it is appropriate

    :param browser: The selenium webdriver instance
    :param post_link:
    :param dont_like: hashtags of inappropriate phrases
    :param mandatory_words: words of appropriate phrases
    :param ignore_if_contains:
    :param logger: the logger instance
    :return: tuple of
        boolean: True if inappropriate,
        string: the username,
        boolean: True if it is video media,
        string: the message if inappropriate else 'None',
        string: set the scope of the return value
    """
    pass


def like_image(browser, username, blacklist, logger, logfolder, total_liked_img):
    """Likes the browser opened image"""
    pass


def verify_liked_image(browser, logger):
    """Check for a ban on likes using the last liked image"""
    pass


def get_tags(browser, url):
    """Gets all the tags of the given description in the url"""
    pass


def get_links(browser, page, logger, media, element):
    pass


def verify_liking(browser, maximum, minimum, logger):
    """Get the amount of existing existing likes and compare it against maximum
    & minimum values defined by user"""
    pass


def like_comment(browser, original_comment_text, logger):
    """Like the given comment"""
    pass
