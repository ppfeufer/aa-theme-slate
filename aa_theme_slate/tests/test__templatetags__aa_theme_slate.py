"""
Unit tests for AA Theme Slate template tags.

This module contains unit tests for custom template tags used in the AA Theme Slate.
The tests ensure that the template tags behave as expected under various conditions.
"""

# Standard Library
from types import SimpleNamespace
from unittest.mock import MagicMock, patch

# Django
from django.template import Context, Template
from django.test import override_settings

# Alliance Auth
from allianceauth.utils.testing import NoSocketsTestCase

# AA Theme Slate
from aa_theme_slate.templatetags.aa_theme_slate import slate_sri, startswith


class TestSlateSri(NoSocketsTestCase):
    """
    Test the slate_sri template tag
    """

    @patch("aa_theme_slate.templatetags.aa_theme_slate.sri")
    def test_uses_sri_attrs_when_available(self, mock_sri) -> None:
        """
        Test the django-sri >= 1 sri_attrs branch
        """

        mock_sri.sri_attrs.return_value = (
            'integrity="sha384-test" crossorigin="anonymous"'
        )

        result = slate_sri(path="css/slate.min.css")

        self.assertEqual(
            first=result,
            second='integrity="sha384-test" crossorigin="anonymous"',
        )
        mock_sri.sri_attrs.assert_called_once_with("css/slate.min.css")

    @override_settings(USE_SRI=False)
    @patch(
        "aa_theme_slate.templatetags.aa_theme_slate.sri",
        new=SimpleNamespace(),
    )
    def test_returns_empty_when_sri_disabled(self) -> None:
        """
        Test the legacy branch with SRI disabled
        """

        result = slate_sri(path="css/slate.min.css")

        self.assertEqual(first=result, second="")

    @override_settings(USE_SRI=True)
    @patch("aa_theme_slate.templatetags.aa_theme_slate.flatatt")
    def test_returns_integrity_attributes_when_sri_enabled(self, mock_flatatt) -> None:
        """
        Test the legacy branch with SRI enabled
        """

        mock_flatatt.return_value = 'integrity="sha384-test" crossorigin="anonymous"'
        mock_sri_integrity_static = MagicMock(return_value="sha384-test")
        legacy_sri = SimpleNamespace(sri_integrity_static=mock_sri_integrity_static)

        with patch(
            "aa_theme_slate.templatetags.aa_theme_slate.sri",
            new=legacy_sri,
        ):
            result = slate_sri(path="css/slate.min.css")

        self.assertEqual(
            first=result,
            second='integrity="sha384-test" crossorigin="anonymous"',
        )
        mock_sri_integrity_static.assert_called_once_with("css/slate.min.css")
        mock_flatatt.assert_called_once_with(
            {"integrity": "sha384-test", "crossorigin": "anonymous"}
        )


class TestStartswith(NoSocketsTestCase):
    """
    Unit test class for verifying the functionality of AA Theme Slate template tags.

    This class contains test cases to ensure that the custom template tags
    used in the AA Theme Slate behave as expected under various conditions.
    """

    def setUp(self):
        """
        Sets up the test context for the test cases.

        This method initializes a Django template context with a predefined
        content string. The context is used in the template rendering tests
        to verify the behavior of custom template tags.

        :return:
        :rtype:
        """

        self.context = Context(
            {"content": "Lorem ipsum dolor sit amet, consectetur adipiscing elit."}
        )

    def test_should_return_content_when_string_starts_with_substring(self):
        """
        Tests that the template renders the content when the string starts with the specified substring.

        This test verifies that the custom `startswith` filter correctly identifies
        when the `content` string begins with the substring "Lorem" and ensures
        that the content is included in the rendered template.

        :return: None
        """

        template_to_render = Template(
            "{% load aa_theme_slate %}"
            '{% if content|startswith:"Lorem" %}{{ content }}{% endif %}'
        )
        rendered_template = template_to_render.render(self.context)

        self.assertInHTML(
            needle="Lorem ipsum dolor sit amet, consectetur adipiscing elit.",
            haystack=rendered_template,
        )
        self.assertTrue(
            expr=startswith(
                haystack="Lorem ipsum dolor sit amet",
                needle="Lorem",
            )
        )

    def test_should_not_return_content_when_string_does_not_start_with_substring(self):
        """
        Tests that the template does not render the content when the string does not start with the specified substring.

        This test verifies that the custom `startswith` filter correctly identifies
        when the `content` string does not begin with the substring "ipsum" and ensures
        that the content is excluded from the rendered template.

        :return: None
        """

        template_to_render = Template(
            "{% load aa_theme_slate %}"
            '{% if content|startswith:"ipsum" %}{{ content }}{% endif %}'
        )
        rendered_template = template_to_render.render(self.context)

        self.assertNotIn(
            member="Lorem ipsum dolor sit amet, consectetur adipiscing elit.",
            container=rendered_template,
        )
        self.assertFalse(
            expr=startswith(
                haystack="Lorem ipsum dolor sit amet",
                needle="ipsum",
            )
        )
