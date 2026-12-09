from django.core.cache import cache


def _key(email):
    return f'user_app:verification-limit:{email}'


def is_code_limited(email):
    return cache.get(_key(email), False)


def set_code_limited(email):
    cache.set(_key(email), True, timeout=60)
