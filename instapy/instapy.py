"""OS Modules environ method to get the setup vars from the Environment"""
# import built-in & third-party modules
import csv
import json
import logging
import logging.handlers
import os
import random
import time
import unicodedata
from contextlib import contextmanager
from copy import deepcopy
from datetime import datetime, timedelta
from logging.handlers import RotatingFileHandler
from math import ceil
from platform import python_version
from sys import platform

import requests
from selenium import webdriver
from selenium.webdriver import DesiredCapabilities
from selenium.webdriver.common.by import By

try:
    from pyvirtualdisplay import Display
except ModuleNotFoundError:
    pass

# import exceptions
from selenium.common.exceptions import NoSuchElementException

# import InstaPy modules
from . import __version__
from .browser import close_browser, set_selenium_local_session
from .clarifai_util import check_image
from .comment_util import comment_image, get_comments_on_post, process_comments
from .commenters_util import (
    extract_information,
    get_photo_urls_from_profile,
    users_liked,
)
from .constants import MEDIA_PHOTO, MEDIA_VIDEO
from .database_engine import get_database
from .exceptions import InstaPyError
from .file_manager import get_logfolder, get_workspace
from .like_util import (
    check_link,
    get_links_for_location,
    get_links_for_tag,
    get_links_for_username,
    get_links_from_feed,
    get_tags,
    like_comment,
    like_image,
    verify_liking,
)
from .login_util import login_user
from .pods_util import (
    comment_restriction,
    get_recent_posts_from_pods,
    group_posts,
    share_my_post_with_pods,
    share_with_pods_restriction,
)
from .print_log_writer import log_follower_num, log_following_num
from .relationship_tools import (
    get_fans,
    get_followers,
    get_following,
    get_mutual_following,
    get_nonfollowers,
    get_unfollowers,
)
from .settings import Settings, localize_path
from .story_util import watch_story
from .text_analytics import text_analysis, yandex_supported_languages
from .time_util import set_sleep_percentage, sleep
from .unfollow_util import (
    dump_follow_restriction,
    follow_restriction,
    follow_user,
    get_follow_requests,
    get_given_user_followers,
    get_given_user_following,
    set_automated_followed_pool,
    unfollow,
    unfollow_user,
)
from .util import (
    dump_record_activity,
    file_handling,
    get_active_users,
    get_bounding_box,
    get_cord_location,
    highlight_print,
    interruption_handler,
    parse_cli_args,
    save_account_progress,
    scroll_down,
    truncate_float,
    validate_username,
    web_address_navigator,
)
from .xpath import read_xpath


class InstaPy:
    """Class to be instantiated to use the script"""

    def __init__(
        self,
        username: str = None,
        password: str = None,
        nogui: bool = False,
        selenium_local_session: bool = True,
        browser_profile_path: str = None,
        page_delay: int = 25,
        show_logs: bool = True,
        headless_browser: bool = False,
        proxy_username: str = None,
        proxy_password: str = None,
        proxy_address: str = None,
        proxy_port: str = None,
        disable_image_load: bool = False,
        multi_logs: bool = True,
        log_handler=None,  # TODO function type ?
        geckodriver_path: str = None,
        split_db: bool = False,
        bypass_security_challenge_using: str = "email",
        security_codes: int = 0000,
        want_check_browser: bool = True,
        browser_executable_path: str = None,
        geckodriver_log_level: str = "info",  # "info" by default
    ):
        print("InstaPy Version: {}".format(__version__))
        cli_args = parse_cli_args()
        username = cli_args.username or username
        password = cli_args.password or password
        page_delay = cli_args.page_delay or page_delay
        headless_browser = cli_args.headless_browser or headless_browser
        proxy_address = cli_args.proxy_address or proxy_address
        proxy_port = cli_args.proxy_port or proxy_port
        disable_image_load = cli_args.disable_image_load or disable_image_load
        split_db = cli_args.split_db or split_db
        want_check_browser = cli_args.want_check_browser or want_check_browser

        Settings.InstaPy_is_running = True
        # workspace must be ready before anything
        if not get_workspace():
            raise InstaPyError("Oh no! I don't have a workspace to work at :'(")

        # virtual display to hide browser (not supported on Windows)
        self.nogui = nogui
        if self.nogui:
            if not platform.startswith("win32"):
                self.display = Display(visible=0, size=(800, 600))
                self.display.start()
            else:
                raise InstaPyError("The 'nogui' parameter isn't supported on Windows.")

        self.browser = None
        self.page_delay = page_delay
        self.disable_image_load = disable_image_load
        self.bypass_security_challenge_using = bypass_security_challenge_using
        self.security_codes = security_codes

        # choose environment over static typed credentials
        self.username = os.environ.get("INSTA_USER") or username
        self.password = os.environ.get("INSTA_PW") or password

        Settings.profile["name"] = self.username

        self.split_db = split_db
        if self.split_db:
            Settings.database_location = localize_path(
                "db", "instapy_{}.db".format(self.username)
            )

        self.want_check_browser = want_check_browser

        self.do_comment = False
        self.comment_percentage = 0
        self.comments = ["Cool!", "Nice!", "Looks good!"]
        self.photo_comments = []
        self.video_comments = []

        self.do_reply_to_comments = False
        self.reply_to_comments_percent = 0
        self.comment_replies = []
        self.photo_comment_replies = []
        self.video_comment_replies = []

        self.liked_img = 0
        self.already_liked = 0
        self.liked_comments = 0
        self.commented = 0
        self.replied_to_comments = 0
        self.followed = 0
        self.already_followed = 0
        self.unfollowed = 0
        self.followed_by = 0
        self.following_num = 0
        self.inap_img = 0
        self.not_valid_users = 0
        self.video_played = 0
        self.already_Visited = 0
        self.stories_watched = 0
        self.reels_watched = 0

        self.follow_times = 1
        self.share_times = 1
        self.comment_times = 1
        self.do_follow = False
        self.follow_percentage = 0
        self.dont_include = set()
        self.white_list = set()
        self.blacklist = {"enabled": "True", "campaign": ""}
        self.automatedFollowedPool = {"all": [], "eligible": []}
        self.do_like = False
        self.like_percentage = 0
        self.do_comment_liked_photo = False
        self.do_story = False
        self.story_percentage = 0
        self.story_simulate = False
        self.smart_hashtags = []
        self.smart_location_hashtags = []

        self.dont_like = ["sex", "nsfw"]
        self.mandatory_words = []
        self.ignore_if_contains = []
        self.ignore_users = []

        self.user_interact_amount = 0
        self.user_interact_media = None
        self.user_interact_percentage = 0
        self.user_interact_random = False
        self.dont_follow_inap_post = True

        self.use_clarifai = False
        self.clarifai_api_key = None
        self.clarifai_models = []
        self.clarifai_workflow = []
        self.clarifai_probability = 0.50
        self.clarifai_img_tags = []
        self.clarifai_img_tags_skip = []
        self.clarifai_full_match = False
        self.clarifai_check_video = False
        self.clarifai_proxy = None

        self.potency_ratio = None  # 1.3466
        self.delimit_by_numbers = None

        self.max_followers = None  # 90000
        self.max_following = None  # 66834
        self.min_followers = None  # 35
        self.min_following = None  # 27

        self.delimit_liking = False
        self.liking_approved = True
        self.max_likes = 1000
        self.min_likes = 0

        self.delimit_commenting = False
        self.commenting_approved = True
        self.max_comments = 35
        self.min_comments = 0
        self.comments_mandatory_words = []
        self.max_posts = None
        self.min_posts = None
        self.skip_business_categories = []
        self.skip_bio_keyword = []
        self.mandatory_bio_keywords = []
        self.dont_skip_business_categories = []
        self.skip_business = False
        self.skip_non_business = False
        self.skip_no_profile_pic = False
        self.skip_private = True
        self.skip_public = False
        self.skip_public_percentage = 0
        self.skip_business_percentage = 100
        self.skip_no_profile_pic_percentage = 100
        self.skip_private_percentage = 100
        self.relationship_data = {username: {"all_following": [], "all_followers": []}}

        self.simulation = {"enabled": True, "percentage": 100}

        self.mandatory_language = False
        self.mandatory_character = []
        self.check_letters = {}

        # use this variable to terminate the nested loops after quotient
        # reaches
        self.quotient_breach = False
        # hold the consecutive jumps and set max of it used with QS to break
        # loops
        self.jumps = {
            "consequent": {"likes": 0, "comments": 0, "follows": 0, "unfollows": 0},
            "limit": {"likes": 7, "comments": 3, "follows": 5, "unfollows": 4},
        }

        self.allowed_pod_topics = [
            "general",
            "fashion",
            "food",
            "travel",
            "sports",
            "entertainment",
        ]
        self.allowed_pod_engagement_modes = ["no_comments", "light", "normal", "heavy"]

        # stores the features' name which are being used by other features
        self.internal_usage = {}

        self.aborting = False
        self.start_time = time.time()

        # proxy address
        self.proxy_address = proxy_address

        # assign logger
        self.show_logs = show_logs
        Settings.show_logs = show_logs or None
        self.multi_logs = multi_logs
        self.logfolder = get_logfolder(self.username, self.multi_logs)
        self.logger = self.get_instapy_logger(self.show_logs, log_handler)

        get_database(make=True)  # IMPORTANT: think twice before relocating

        if selenium_local_session:
            self.browser, err_msg = set_selenium_local_session(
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
                self.logfolder,
                self.logger,
                geckodriver_log_level,
            )
            if len(err_msg) > 0:
                raise InstaPyError(err_msg)

    def get_instapy_logger(self, show_logs: bool, log_handler=None):
        """
        Handles the creation and retrieval of loggers to avoid
        re-instantiation.
        """
        pass

    def set_selenium_remote_session(
        self, logger, selenium_url: str = "", selenium_driver=None
    ):
        """
        Starts remote session for a selenium server.
        Creates a new selenium driver instance for remote session or uses
        provided one. Useful for docker setup.

        :param selenium_url: string
        :param selenium_driver: selenium WebDriver
        :return: self
        """
        pass

    def login(self):
        """Used to login the user either with the username and password"""
        pass

    def set_sleep_reduce(self, percentage: int):
        pass

    def set_action_delays(
        self,
        enabled: bool = False,
        like: int = None,
        comment: int = None,
        follow: int = None,
        unfollow: int = None,
        story: int = None,
        randomize: bool = False,
        random_range_from: int = None,
        random_range_to: int = None,
        safety_match: bool = True,
    ):
        """Set custom sleep delay after actions"""
        pass

    def set_do_comment(
        self,
        enabled: bool = False,
        comment_liked_photo: bool = False,
        percentage: int = 0,
    ):
        """
        Defines if images should be commented or not.
        E.g. percentage=25 means every ~4th picture will be commented.
        """
        pass

    def set_comments(self, comments: list = [], media: str = None):
        """
        Sets the possible posted comments.
        'What an amazing shot :heart_eyes: !' is an example for using emojis.
        """
        pass

    def set_do_follow(self, enabled: bool = False, percentage: int = 0, times: int = 1):
        """Defines if the user of the liked image should be followed"""
        pass

    def set_do_like(self, enabled: bool = False, percentage: int = 0):
        pass

    def set_do_story(
        self, enabled: bool = False, percentage: int = 0, simulate: bool = False
    ):
        """
        configure stories
        enabled: to add story to interact
        percentage: how much to watch
        simulate: if True, we will simulate watching (faster),
                  but nothing will be seen on the browser window
        """
        pass

    def set_dont_like(self, tags: list = []):
        """Changes the possible restriction tags, if one of this
        words is in the description, the image won't be liked but user
        still might be unfollowed"""
        pass

    def set_mandatory_words(self, tags: list = []):
        """Changes the possible restriction tags, if all of this
        hashtags is in the description, the image will be liked"""
        pass

    def set_user_interact(
        self,
        amount: int = 10,
        percentage: int = 100,
        randomize: bool = False,
        media: str = None,
    ):
        """Define if posts of given user should be interacted"""
        pass

    def set_ignore_users(self, users: list = []):
        """Changes the possible restriction to users, if a user who posts
        is one of these, the image won't be liked"""
        pass

    def set_ignore_if_contains(self, words: list = []):
        """Ignores the don't likes if the description contains
        one of the given words"""
        pass

    def set_dont_include(self, friends: list = None):
        """Defines which accounts should not be unfollowed"""
        pass

    def set_switch_language(self, option: bool = True):
        pass

    def set_use_clarifai(
        self,
        enabled: bool = False,
        api_key: str = None,
        models: list = ["general"],
        workflow: list = [],
        probability: float = 0.50,
        full_match: bool = False,
        check_video: bool = False,
        proxy: str = None,
    ):
        """
        Defines if the clarifai img api should be used
        Which 'project' will be used (only 5000 calls per month)

        Raises:
            InstaPyError if os is windows
        """
        pass

    def set_smart_hashtags(
        self,
        tags: list = None,
        limit: int = 3,
        sort: str = "top",
        log_tags: bool = True,
    ):
        """Generate smart hashtags based on https://displaypurposes.com/"""
        pass

    def set_smart_location_hashtags(
        self, locations: list, radius: int = 10, limit: int = 3, log_tags: bool = True
    ):
        """Generate smart hashtags based on https://apidisplaypurposes.com/map"""
        pass

    def set_mandatory_language(
        self, enabled: bool = False, character_set: list = ["LATIN"]
    ):
        """Restrict the description of the image to a character set"""
        pass

    def clarifai_check_img_for(
        self,
        tags: list = None,
        tags_skip: list = None,
        comment: bool = False,
        comments: list = None,
    ):
        """Defines the tags the images should be checked for"""
        pass

    def query_clarifai(self):
        """Method for querying Clarifai using parameters set in
        clarifai_check_img_for"""
        pass

    def follow_commenters(
        self,
        usernames: list,
        amount: int = 10,
        daysold: int = 365,
        max_pic: int = 50,
        sleep_delay: int = 600,
        interact: bool = False,
    ):
        """Follows users' commenters"""
        pass

    def follow_likers(
        self,
        usernames: list,
        photos_grab_amount: int = 3,
        follow_likers_per_photo: int = 3,
        randomize: bool = True,
        sleep_delay: int = 600,
        interact: bool = False,
    ):
        """Follows users' likers"""
        pass

    def follow_by_list(
        self,
        followlist: list,
        times: int = 1,
        sleep_delay: int = 600,
        interact: bool = False,
    ):
        """Allows to follow by any scrapped list"""
        pass

    def set_relationship_bounds(
        self,
        enabled: bool = False,
        potency_ratio: float = None,
        delimit_by_numbers: bool = None,
        min_posts: int = None,
        max_posts: int = None,
        max_followers: int = None,
        max_following: int = None,
        min_followers: int = None,
        min_following: int = None,
    ):
        """Sets the potency ratio and limits to the provide an efficient
        activity between the targeted masses"""
        pass

    def validate_user_call(self, user_name: str):
        """Short call of validate_username() function"""
        pass

    def fetch_smart_comments(self, is_video: bool, temp_comments: list):
        pass

    def set_skip_users(
        self,
        skip_private: bool = True,
        private_percentage: int = 100,
        skip_public: bool = False,
        public_percentage: int = 100,
        skip_no_profile_pic: bool = False,
        no_profile_pic_percentage: int = 100,
        skip_business: bool = False,
        business_percentage: int = 100,
        skip_business_categories: list = [],
        dont_skip_business_categories: list = [],
        skip_non_business: bool = False,
        skip_bio_keyword: list = [],
        mandatory_bio_keywords: list = [],
    ):

        pass
                    # dont_skip_business_categories = [] Setted by default
                    # in init

    def set_delimit_liking(
        self, enabled: bool = False, max_likes: int = None, min_likes: int = None
    ):

        pass

    def set_delimit_commenting(
        self,
        enabled: bool = False,
        max_comments: int = None,
        min_comments: int = None,
        comments_mandatory_words: list = [],
    ):

        pass

    def set_simulation(self, enabled: bool = True, percentage: int = 100):
        """Sets aside simulation parameters"""
        pass

    def like_by_locations(
        self,
        locations: list = None,
        amount: int = 50,
        media: str = None,
        skip_top_posts: bool = True,
        randomize: bool = False,
    ):
        """Likes (default) 50 images per given locations"""
        pass

    def comment_by_locations(
        self,
        locations: list = None,
        amount: int = 50,
        media: str = None,
        skip_top_posts: bool = True,
    ):
        """Likes (default) 50 images per given locations"""
        pass

    def like_by_tags(
        self,
        tags: list = None,
        use_random_tags: bool = False,
        amount: int = 50,
        skip_top_posts: bool = True,
        use_smart_hashtags: bool = False,
        use_smart_location_hashtags: bool = False,
        interact: bool = False,
        randomize: bool = False,
        media: str = None,
    ):
        """Likes (default) 50 images per given tag"""
        pass

    def like_by_users(
        self,
        usernames: list,
        amount: int = 10,
        randomize: bool = False,
        media: str = None,
    ):
        """Likes some amounts of images for each usernames"""
        pass

    def interact_by_users(
        self,
        usernames: list,
        amount: int = 10,
        randomize: bool = False,
        media: str = None,
    ):
        """Likes some amounts of images for each usernames"""
        pass

    def interact_by_users_tagged_posts(
        self,
        usernames: list,
        amount: int = 10,
        randomize: bool = False,
        media: str = None,
    ):
        """Likes some amounts of tagged images for each usernames"""
        pass

    def like_from_image(self, url: str, amount: int = 50, media: str = None):
        """Gets the tags from an image and likes 50 images for each tag"""
        pass

    def interact_user_followers(
        self, usernames: list, amount: int = 10, randomize: bool = False
    ):
        """
        Interact with the people that a given user is followed by.

        set_do_comment, set_do_follow and set_do_like are applicable.

        :param usernames: List of users to interact with their followers.
        :param amount: Amount of followers to interact with.
        :param randomize: If followers should be chosen randomly.
        """
        pass

    def interact_user_likers(
        self,
        usernames: list,
        posts_grab_amount: int = 3,
        interact_likers_per_post: int = 3,
        randomize: bool = False,
    ):
        """
        Interact with the likers of given user's posts.

        set_do_comment, set_do_follow and set_do_like are applicable.

        :param usernames: List of users with whose likers to interact.
        :param posts_grab_amount: Amount of posts to get the likers from per given user.
        :param interact_likers_per_post: Amount of likers to be interacted with per post.
        :param randomize: If followers should be chosen randomly.
        """
        pass

    def interact_user_following(
        self, usernames: list, amount: int = 10, randomize: bool = False
    ):

        pass

    def follow_user_followers(
        self,
        usernames: list,
        amount: int = 10,
        randomize: bool = False,
        interact: bool = False,
        sleep_delay: int = 600,
    ):
        """Follow the `Followers` of given users"""
        pass

    def follow_user_following(
        self,
        usernames: list,
        amount: int = 10,
        randomize: bool = False,
        interact: bool = False,
        sleep_delay: int = 600,
    ):
        """Follow the `Following` of given users"""
        pass

    def unfollow_users(
        self,
        amount: int = 10,
        custom_list_enabled: bool = False,
        custom_list: list = [],
        custom_list_param: str = "all",
        instapy_followed_enabled: bool = False,
        instapy_followed_param: str = "all",
        nonFollowers: bool = False,
        allFollowing: bool = False,
        style: str = "FIFO",
        unfollow_after: int = None,
        delay_followbackers: int = 0,  # 864000 = 10 days, 0 = don't delay
        sleep_delay: int = 600,
    ):
        """Unfollows (default) 10 users from your following list"""
        pass

    def remove_follow_requests(self, amount: int = 200, sleep_delay: int = 600):
        """Remove user unaccepted follow requests"""
        pass

    def like_by_feed(self, amount, randomize, unfollow, interact):
        """
        Like the users feed

        :param amount: Specifies how many total likes you want to perform
        :param randomize: randomly skips posts to be liked on your feed
        :param unfollow: unfollows the author of a post which was considered inappropriate
        :param interact: visits the author's profile page of a
        """
        pass

    def like_by_feed_generator(
        self,
        amount: int = 50,
        randomize: bool = False,
        unfollow: bool = False,
        interact: bool = False,
    ):
        """
        Like the users feed

        :param amount: Specifies how many total likes you want to perform
        :param randomize: randomly skips posts to be liked on your feed
        :param unfollow: unfollows the author of a post which was considered inappropriate
        :param interact: visits the author's profile page of a
        """
        pass

    def set_dont_unfollow_active_users(
        self, enabled: bool = False, posts: int = 4, boundary: int = 500
    ):
        """Prevents unfollow followers who have liked one of
        your latest X posts"""
        pass

    def set_blacklist(self, enabled: bool, campaign: str):
        """
         Enable/disable blacklist. If enabled, adds users to a blacklist
        after interact with and adds users to dont_include list
        """
        pass

    def grab_followers(
        self,
        username: str = None,
        amount: int = None,
        live_match: bool = False,
        store_locally: bool = True,
        verified_only: bool = False,
    ):
        """
         Gets and returns `followers` information of given user
        in desired amount, also, saves locally
        """
        pass

    def grab_following(
        self,
        username: str = None,
        amount: int = None,
        live_match: bool = False,
        store_locally: bool = True,
    ):
        """
         Gets and returns `following` information of given user
        in desired amount, also, saves locally
        """
        pass

    def pick_unfollowers(
        self,
        username: str = None,
        compare_by: str = "latest",
        compare_track: str = "first",
        live_match: bool = False,
        store_locally: bool = True,
        print_out: bool = True,
    ):
        """
         Compares the `followers` stored in a latest local
        copy against either lively generated data or previous
        local copy and returns absent followers
        """
        pass

    def pick_nonfollowers(
        self, username: str = None, live_match: bool = False, store_locally: bool = True
    ):
        """Returns Nonfollowers data of a given user"""
        pass

    def pick_fans(
        self, username: str = None, live_match: bool = False, store_locally: bool = True
    ):
        """
         Returns Fans data- all of the usernames who do follow
        the user WHOM user itself do not follow back
        """
        pass

    def pick_mutual_following(
        self, username: str = None, live_match: bool = False, store_locally: bool = True
    ):
        """
         Returns Mutual Following data- all of the usernames who
        do follow the user WHOM user itself also do follow back
        """
        pass

    def end(self, threaded_session: bool = False):
        """Closes the current session"""
        pass

    def follow_by_locations(
        self,
        locations: list = [],
        amount: int = 50,
        media: str = None,
        skip_top_posts: bool = True,
    ):
        pass

    def follow_by_tags(
        self,
        tags: list = [],
        amount: int = 50,
        skip_top_posts: bool = True,
        use_smart_hashtags: bool = False,
        use_smart_location_hashtags: bool = False,
        randomize: bool = False,
        media: str = None,
        interact: bool = False,
    ):

        pass

    def interact_by_URL(
        self, urls: list = [], randomize: bool = False, interact: bool = False
    ):
        """Interact on posts at given URLs"""
        pass

    def set_quota_supervisor(
        self,
        enabled: bool = False,
        sleep_after: list = [],
        sleepyhead: bool = False,
        stochastic_flow: bool = False,
        notify_me: bool = False,
        peak_likes_hourly: int = None,
        peak_likes_daily: int = None,
        peak_comments_hourly: int = None,
        peak_comments_daily: int = None,
        peak_follows_hourly: int = None,
        peak_follows_daily: int = None,
        peak_unfollows_hourly: int = None,
        peak_unfollows_daily: int = None,
        peak_server_calls_hourly: int = None,
        peak_server_calls_daily: int = None,
    ):
        """
        Sets aside QS configuration ANY time in a session
        """
        pass

    @contextmanager
    def feature_in_feature(self, feature, validate_users):
        """
         Use once a host feature calls a guest
        feature WHERE guest needs special behaviour(s)
        """
        pass

    def live_report(self):
        """Report live sessional statistics"""
        pass

    def set_do_reply_to_comments(self, enabled: bool = False, percentage: int = 0):
        """Define if the comments on posts should be replied"""
        pass

    def set_comment_replies(self, replies: list = [], media: str = None):
        """Set the replies to comments"""
        pass

    def set_use_meaningcloud(
        self,
        enabled: bool = False,
        license_key: str = None,
        polarity: str = "P",
        agreement: str = None,
        subjectivity: str = None,
        confidence: bool = 100,
    ):
        """Set MeaningCloud Sentiment Analysis API configuration"""
        pass

    def set_use_yandex(
        self,
        enabled: bool = False,
        API_key: str = None,
        match_language: bool = False,
        language_code: str = "en",
    ):
        """Set Yandex Translate API configuration"""
        pass

    def interact_by_comments(
        self,
        usernames: list = None,
        posts_amount: int = 10,
        comments_per_post: int = 1,
        reply: bool = False,
        interact: bool = False,
        randomize: bool = False,
        media: str = None,
    ):
        """
         Like comments of people on posts, reply to them
        and also interact with those commenters
        """
        pass

    def is_mandatory_character(self, uchr):
        pass

    def run_time(self):
        """Get the time session lasted in seconds"""
        pass

    def check_character_set(self, unistr):
        pass

    def accept_follow_requests(self, amount: int = 100, sleep_delay: int = 1):
        """Accept pending follow requests from activity feed"""
        pass

    def join_pods(self, topic: str = "general", engagement_mode: str = "normal"):
        """Join pods"""
        pass

    def engage_with_posts(self, pod_posts, modespecific_comment_percentage):
        pass

    def story_by_tags(self, tags: list = None):
        """Watch stories for specific tag(s)"""
        pass

    def story_by_users(self, users: list = None):
        """Watch stories for specific user(s)"""
        pass

    def target_list(self, file):
        """Extracts target list from text file"""
        pass
