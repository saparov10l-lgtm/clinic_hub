from django.core.cache import cache

from ..models import SMSVerification

CODE_TTL = 5 * 60


def _code_cache_key(email):
    return f'user_app:verification-code:{email.lower().strip()}'


def save_code_to_cache(email, code, timeout=CODE_TTL):
    cache.set(_code_cache_key(email), code, timeout=timeout)


def code_valid(email, code):
    if cache.get(_code_cache_key(email)) != code:
        return False

    verification = (
        SMSVerification.objects.filter(
            email=email.lower().strip(),
            code=code,
            is_used=False,
        )
        .order_by('-created_at')
        .first()
    )
    return verification is not None and verification.is_code_valid()


def delete_code_from_cache(email):
    normalized_email = email.lower().strip()
    cache.delete(_code_cache_key(normalized_email))
    SMSVerification.objects.filter(
        email=normalized_email,
        is_used=False,
    ).update(is_used=True)
