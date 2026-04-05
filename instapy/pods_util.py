# import built-in & third-party modules
import requests
import sqlite3

# import InstaPy modules
from .settings import Settings
from .database_engine import get_database

# import exceptions


def get_server_endpoint(topic):
    pass


def get_recent_posts_from_pods(topic, logger):
    """fetches all recent posts shared with pods"""
    pass


def group_posts(posts, logger):
    pass


def share_my_post_with_pods(postid, topic, engagement_mode, logger):
    """share_my_post_with_pod"""
    pass


def share_with_pods_restriction(operation, postid, limit, logger):
    """Keep track of already shared posts"""
    pass


def comment_restriction(operation, postid, limit, logger):
    """Keep track of already shared posts"""
    pass
