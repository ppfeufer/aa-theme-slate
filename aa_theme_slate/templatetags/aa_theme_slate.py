"""
Template filter for AA Theme Slate templates
"""

# Third Party
from sri.templatetags import sri

# Django
from django.conf import settings
from django.forms.utils import flatatt
from django.template.defaulttags import register


@register.filter
def startswith(haystack: str | None, needle: str) -> bool:
    """
    Custom Django template filter to check if a string starts with a specified substring.

    This filter can be used in Django templates to evaluate whether the given string
    starts with the provided substring. If the condition is met,
    it returns `True`; otherwise, `False`.

    Usage:
        {% load aa_theme_slate %}

        {% if string|startswith:"substring" %}
            <!-- Render content if the string starts with the substring -->
        {% endif %}

    :param haystack: The string to be checked.
    :type haystack: str
    :param needle: The substring to check for at the start of `haystack`.
    :type needle: str
    :return: `True` if `haystack` starts with `needle`, otherwise `False`.
    :rtype: bool
    """

    return bool(haystack and haystack.startswith(needle))


@register.simple_tag
def slate_sri(path: str) -> str:
    """
    Template tag :: get SRI attributes for a static file
    example: <script src="{% static 'js/app.js' %}" {% slate_sri 'js/app.js' %}></script>

    :param path:
    :return:
    """

    if hasattr(sri, "sri_attrs"):
        return sri.sri_attrs(path)

    # AA 5 uses django-sri < 1, which provides the hash separately.
    if not getattr(settings, "USE_SRI", not settings.DEBUG):
        return ""

    return flatatt(
        {"integrity": sri.sri_integrity_static(path), "crossorigin": "anonymous"}
    )
