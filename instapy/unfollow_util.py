""" Module which handles the follow features like unfollowing and following """
# import built-in & third-party modules
import csv
import json
import os
import random
import sqlite3
from datetime import datetime, timedelta
from math import ceil

# import exceptions
from selenium.common.exceptions import (
    ElementNotVisibleException,
    NoSuchElementException,
    WebDriverException,
)
from selenium.webdriver.common.by import By

from .database_engine import get_database
from .event import Event
from .follow_util import get_following_status
from .print_log_writer import (
    get_log_time,
    log_followed_pool,
    log_record_all_unfollowed,
    log_uncertain_unfollowed_pool,
)
from .quota_supervisor import quota_supervisor
from .relationship_tools import get_followers, get_following, get_nonfollowers

# import InstaPy modules
from .time_util import sleep
from .util import (
    add_user_to_blacklist,
    click_element,
    click_visibly,
    delete_line_from_file,
    emergency_exit,
    find_user_id,
    format_number,
    get_action_delay,
    get_epoch_time_diff,
    get_query_hash,
    get_relationship_counts,
    is_follow_me,
    is_page_available,
    reload_webpage,
    truncate_float,
    update_activity,
    web_address_navigator,
)
from .xpath import read_xpath


def set_automated_followed_pool(
    username,
    unfollow_after,
    logger,
    logfolder,
    delay_followbackers,
    pool="followedPool",
):
    """Generate a user list based on the InstaPy followed usernames"""
    pass


def unfollow(
    browser,
    username,
    amount,
    customList,
    InstapyFollowed,
    nonFollowers,
    allFollowing,
    style,
    automatedFollowedPool,
    relationship_data,
    dont_include,
    white_list,
    sleep_delay,
    jumps,
    delay_followbackers,
    logger,
    logfolder,
):
    """Unfollows the given amount of users"""
    pass


def follow_user(browser, track, login, user_name, button, blacklist, logger, logfolder):
    """Follow a user either from the profile page or post page or dialog box"""
    pass


def scroll_to_bottom_of_followers_list(browser):
    pass


def get_users_through_dialog_with_graphql(
    browser,
    login,
    user_name,
    amount,
    users_count,
    randomize,
    dont_include,
    blacklist,
    follow_times,
    simulation,
    channel,
    jumps,
    logger,
    logfolder,
    edge_followed_by,
):

    # TODO: simulation implementation

    pass


def dialog_username_extractor(buttons):
    """Extract username of a follow button from a dialog box"""
    pass


def follow_through_dialog(
    browser,
    login,
    person_list,
    buttons,
    amount,
    dont_include,
    blacklist,
    follow_times,
    jumps,
    logger,
    logfolder,
):
    """Will follow username directly inside a dialog box"""
    pass


def get_given_user_followers(
    browser,
    login,
    user_name,
    amount,
    dont_include,
    randomize,
    blacklist,
    follow_times,
    simulation,
    jumps,
    logger,
    logfolder,
):
    """
    For the given username, follow their followers.

    :param browser: webdriver instance
    :param login:
    :param user_name: given username of account to follow
    :param amount: the number of followers to follow
    :param dont_include: ignore these usernames
    :param randomize: randomly select from users' followers
    :param blacklist:
    :param follow_times:
    :param logger: the logger instance
    :param logfolder: the logger folder
    :return: list of user's followers also followed
    """
    pass


def get_given_user_following(
    browser,
    login,
    user_name,
    amount,
    dont_include,
    randomize,
    blacklist,
    follow_times,
    simulation,
    jumps,
    logger,
    logfolder,
):
    """
    For the given username, follow who they follows.

    :param browser: webdriver instance
    :param login:
    :param user_name: given username of account to follow
    :param amount: the number of followers to follow
    :param dont_include: ignore these usernames
    :param randomize: randomly select from users' followers
    :param blacklist:
    :param follow_times:
    :param logger: the logger instance
    :param logfolder: the logger folder
    :return: list of user's following
    """
    pass


def dump_follow_restriction(profile_name, logger, logfolder):
    """Dump follow restriction data to a local human-readable JSON"""
    pass


def follow_restriction(operation, username, limit, logger):
    """Keep track of the followed users and help avoid excessive follow of
    the same user"""
    pass


def unfollow_user(
    browser,
    track,
    username,
    person,
    person_id,
    button,
    relationship_data,
    logger,
    logfolder,
):
    """Unfollow a user either from the profile or post page or dialog box"""
    pass


def confirm_unfollow(browser):
    """Deal with the confirmation dialog boxes during an unfollow"""
    pass


def post_unfollow_cleanup(
    state, username, person, relationship_data, person_id, logger, logfolder
):
    """Casual local data cleaning after an unfollow"""
    pass


def get_buttons_from_dialog(dialog, channel):
    """Gets buttons from the `Followers` or `Following` dialog boxes"""
    pass


def get_user_id(browser, track, username, logger):
    """Get user's ID either from a profile page or post page"""
    pass


def verify_action(
    browser, action, track, username, person, person_id, logger, logfolder
):
    """Verify if the action has succeeded"""
    pass


def post_unfollow_actions(browser, person, logger):
    pass


def get_follow_requests(browser, amount, sleep_delay, logger, logfolder):
    """Get follow requests from instagram access tool list"""
    pass


def set_followback_in_pool(username, person, person_id, logtime, logger, logfolder):
    # first we delete the user from pool
    pass


def refresh_follow_time_in_pool(
    username, person, person_id, extra_secs, logger, logfolder
):
    # set the new time to now plus extra delay
    pass
