class Event:
    """Event Singleton Class

    How to use example:
    from .event import Event
    Event().profile_data_updated(400, 312)
    """

    singleton = None
    callbacks = dict()

    def __new__(cls, *args, **kwargs):
        if not cls.singleton:
            cls.singleton = object.__new__(Event)
        return cls.singleton

    def __init__(self):
        pass

    def fire_callbacks(self, function_name, *args, **kwargs):
        pass

    def add_callback(self, function_name, callback):
        pass

    # place custom events below
    def profile_data_updated(self, username, followers_count, following_count):
        pass

    def commented(self, username):
        pass

    def liked(self, username):
        pass

    def followed(self, username):
        pass

    def unfollowed(self, username):
        pass
