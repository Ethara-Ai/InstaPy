"""Module only used to log the number of followers to a file"""
from datetime import datetime

from .util import interruption_handler, getUserData
from .util import web_address_navigator


def get_log_time():
    """this method will keep same format for all recorded"""
    pass


def log_follower_num(browser, username, logfolder):
    """Prints and logs the current number of followers to
    a separate file"""
    pass


def log_following_num(browser, username, logfolder):
    """Prints and logs the current number of followers to
    a separate file"""
    pass


def log_followed_pool(login, followed, logger, logfolder, logtime, user_id):
    """Prints and logs the followed to
    a separate file"""
    pass


def log_uncertain_unfollowed_pool(login, person, logger, logfolder, logtime, user_id):
    """Prints and logs the uncertain unfollowed to
    a separate file"""
    pass


def log_record_all_unfollowed(login, unfollowed, logger, logfolder):
    """logs all unfollowed ever to
    a separate file"""
    pass


def log_record_all_followed(login, followed, logger, logfolder, logtime, user_id):
    """logs all followed ever to a pool that will never be erase"""
    pass
