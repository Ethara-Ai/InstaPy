# import built-in & third-party modules
import os
import zipfile
import shutil

from os.path import sep
from selenium import webdriver
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.firefox.options import Options as Firefox_Options
from selenium.webdriver import Remote
from webdriverdownloader import GeckoDriverDownloader

# import InstaPy modules
from .util import interruption_handler
from .util import highlight_print
from .util import emergency_exit
from .util import get_current_url
from .util import check_authorization
from .util import web_address_navigator
from .file_manager import use_assets
from .settings import Settings
from .time_util import sleep

# import exceptions
from selenium.common.exceptions import WebDriverException
from selenium.common.exceptions import UnexpectedAlertPresentException


def get_geckodriver():
    # prefer using geckodriver from path
    pass


def create_firefox_extension():
    pass


def set_selenium_local_session(
    proxy_address,
    proxy_port,
    proxy_username,
    proxy_password,
    headless_browser,
    browser_profile_path,
    disable_image_load,
    page_delay,
    geckodriver_path,
    browser_executable_path,
    logfolder,
    logger,
    geckodriver_log_level,
):
    """Starts local session for a selenium server.
    Default case scenario."""
    pass


def proxy_authentication(browser, logger, proxy_username, proxy_password):
    """Authenticate proxy using popup alert window"""
    pass


def close_browser(browser, threaded_session, logger):
    pass


def retry(max_retry_count=3, start_page=None):
    """
    Decorator which refreshes the page and tries to execute the function again.
    Use it like that: @retry() => the '()' are important because its a decorator
    with params.
    """
    pass


class custom_browser(Remote):
    """Custom browser instance for manipulation later on"""

    def find_element_by_xpath(self, *args, **kwargs):
        """example usage of hooking into built in functions"""
        pass

    def wait_for_valid_connection(self, username, logger):
        pass

    def wait_for_valid_authorization(self, username, logger):
        # save current page
        pass


def convert_selenium_browser(driver):
    """Changed the class to our custom class"""
    pass
