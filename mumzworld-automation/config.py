import os


class Config:
    BASE_URL = os.getenv("MUMZWORLD_WEB_URL", "https://www.mumzworld.com/en")
    EMAIL = os.getenv("MUMZWORLD_EMAIL", "")
    PASSWORD = os.getenv("MUMZWORLD_PASSWORD", "")
    SEARCH_TERM = os.getenv("MUMZWORLD_SEARCH_TERM", "diaper")
    DEFAULT_TIMEOUT = 15

    @classmethod
    def has_credentials(cls):
        return bool(cls.EMAIL.strip() and cls.PASSWORD.strip())
