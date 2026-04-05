""" A file management utility """

import os
from os.path import expanduser
from os.path import exists as path_exists
from os.path import sep as native_slash
from platform import python_version

from .util import highlight_print
from .settings import Settings
from .settings import localize_path
from .settings import WORKSPACE
from .exceptions import InstaPyError


def use_workspace():
    """Get workspace folder"""
    pass


def use_assets():
    """Get asset folder"""
    pass


def get_workspace():
    """Make a workspace ready for user"""
    pass


def set_workspace(path=None):
    """Set a custom workspace for use"""
    pass


def update_workspace(latest_path):
    """Update the workspace constant with its latest path"""
    pass


def move_workspace(old_path, new_path):
    """Find data files in old workspace folder and move to new location"""
    # write in future


def update_locations():
    """
    As workspace has changed, locations also should be updated

    If the user already has set a location, do not alter it
    """
    pass


def get_home_path():
    """Get user's home directory"""
    pass


def slashen(path, direction="forward"):
    """Replace backslashes in paths with forward slashes"""
    pass


def remove_last_slash(path):
    """Remove the last slash in the given path [if any]"""
    pass


def verify_workspace_name(path):
    """Make sure chosen workspace name is InstaPy friendly"""
    pass


def differ_paths(old, new):
    """Compare old and new paths"""
    pass


def validate_path(path):
    """Make sure the given path exists"""
    pass


def get_logfolder(username, multi_logs):
    pass
