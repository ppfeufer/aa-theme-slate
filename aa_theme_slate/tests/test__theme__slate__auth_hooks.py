"""
Tests for the theme auth hooks
"""

# Standard Library
from unittest.mock import patch

# Alliance Auth
from allianceauth.utils.testing import NoSocketsTestCase

# AA Theme Slate
from aa_theme_slate.theme.slate import auth_hooks


class TestAaSlateThemeHook(NoSocketsTestCase):
    """
    Test the theme hook
    """

    def setUp(self):
        """
        Set up the test

        :return:
        :rtype:
        """

        self.theme_hook = auth_hooks.AaSlateThemeHook()

    def test_should_have_correct_name_and_description(self):
        """
        Test should have the correct name and description

        :return:
        :rtype:
        """

        self.assertEqual(first=self.theme_hook.name, second="Slate")
        self.assertEqual(
            first=self.theme_hook.description,
            second="Slate Bootstrap Theme for Alliance Auth",
        )

    def test_should_have_correct_header_padding(self):
        """
        Test should have correct header padding

        :return:
        :rtype:
        """

        self.assertEqual(first=self.theme_hook.header_padding, second="3.6em")


class TestRegisterAaSlateHook(NoSocketsTestCase):
    """
    Test the registration of the theme hook
    """

    @patch("aa_theme_slate.theme.slate.auth_hooks.AaSlateThemeHook")
    def test_should_register_theme_hook(self, mock_theme_hook):
        """
        Test should register theme hook

        :param mock_theme_hook:
        :type mock_theme_hook:
        :return:
        :rtype:
        """

        auth_hooks.register_aa_slate_hook()
        mock_theme_hook.assert_called_once()
