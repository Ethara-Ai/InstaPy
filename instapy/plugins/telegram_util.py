"""
A fully functional TelegramBot to get info on an instapy run
or to control the instapy bot

you will need to create your token on the telegram app and speak with @botfather
you will need to have a username (go to settings -> profile -> Username
"""

from ..util import truncate_float
from telegram.ext import Updater
from telegram.ext import CommandHandler
from telegram.ext import MessageHandler
from telegram.ext import Filters
from telegram.error import (
    TelegramError,
    Unauthorized,
    BadRequest,
    TimedOut,
    ChatMigrated,
    NetworkError,
)
import logging
import requests
import os


class InstaPyTelegramBot:
    """
    Class to handle the instapy telegram bot
    """

    def __init__(
        self,
        token="",
        telegram_username="",
        instapy_session=None,
        debug=True,
        proxy=None,
    ):
        # import pdb; pdb.set_trace()
        # private properties
        self.__logger = logging.getLogger()
        self.__chat_id = None
        self.__updater = None
        self.__context = None

        # public properties
        self.token = token
        self.telegram_username = telegram_username
        self.instapy_session = instapy_session
        self.debug = debug
        self.proxy = proxy
        # should be of type:
        # proxy = {
        #     'proxy_url': 'http://PROXY_HOST:PROXY_PORT/',
        #     # Optional, if you need authentication:
        #     'username': 'PROXY_USER',
        #     'password': 'PROXY_PASS',

        # see if we have a pre-existing chat_id from another run
        if self.instapy_session is not None:
            try:
                telegramfile = open(
                    "{}telegram_chat_id.txt".format(self.instapy_session.logfolder)
                )
            except OSError:
                self.__chat_id = None
            else:
                with telegramfile:
                    self.__chat_id = telegramfile.read()

        # launch the telegram bot already if everything is ready at init
        if (
            (self.token != "")
            and (self.telegram_username != "")
            and (self.instapy_session is not None)
        ):
            self.telegram_bot()

    @property
    def debug(self):
        """
        the debug parameter
        :return:
        """
        pass

    @debug.setter
    def debug(self, value):
        """
        sets the debug if needed
        :param debug:
        :return:
        """
        pass

    def telegram_bot(self):
        """
        Function to initialize a telegram bot that you can talk to and control your InstaPy Bot
        :return:
        """
        pass

    def send_message(self, text=""):
        """
        function to be able to send messages from anywhere else in the instapy code
        :param text: the text of the message you want to send
        remember we cannot send_messages if we don't have the chat_id
        to get the chat_id, user has to send at little one /start to the bot
        :return:
        """
        pass

    @staticmethod
    def telegram_delete_session(session):
        """
        function to force delete the telegram_chat_id.txt file that is in the logs folder
        :param session: the instapy session
        :return:
        """
        pass

    def _start(self, update, context):
        """
        basic /start function
        :param update:
        :param context:
        :return:
        """
        pass

    def _report(self, update, context):
        """
        report live statistics
        :param update:
        :param context:
        :return:
        """
        pass

    def _stop(self, update, context):
        """
        should stop the bot
        :param update:
        :param context:
        :return:
        """
        pass

    def _unknown(self, update, context):
        """
        trap all others commands as unknown
        :return:
        """
        pass

    def _check_authorized(self, update, context):
        """
        check if a user is authorized to use this bot
        :param update:
        :param context:
        :return:
        """
        pass

    def _clean_web_hooks(self):
        """
        make sure no web_hooks are configured already otherwise telegram
        will respond 409
        :return:
        """
        pass

    def _error_callback(self, update, error):
        pass
            # handle all other telegram related errors

    def _live_report(self):
        """
        adapted version of instapy live report function for showing up on a telegram message
        :return:
        """
        pass

    def end(self):
        """
        tidy up things
        :return:
        """
        pass
