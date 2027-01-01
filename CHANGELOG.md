# Change Log

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog] and this project adheres to [Semantic Versioning].

<!--
GitHub MD Syntax:
https://docs.github.com/en/get-started/writing-on-github/getting-started-with-writing-and-formatting-on-github/basic-writing-and-formatting-syntax

Highlighting:
https://docs.github.com/assets/cb-41128/mw-1440/images/help/writing/alerts-rendered.webp

> [!NOTE]
>
> Highlights information that users should take into account, even when skimming.

> [!TIP]
>
> Optional information to help a user be more successful.

> [!IMPORTANT]
>
> Crucial information necessary for users to succeed.

> [!WARNING]
>
> Urgent info that needs immediate user attention to avoid problems.

> [!CAUTION]
>
> Advised about risks or negative outcomes of certain actions.
-->

## [In Development] - Unreleased

<!--
Section Order:

### Added
### Fixed
### Changed
### Deprecated
### Removed
### Security
### Miscellaneous
-->

<!-- Your changes go here -->

### Changed

- Use AA template tag for Django SRI compatibility

## [4.2.0] - 2026-12-07

### Removed

- Support for Python 3.11

## [4.1.0] - 2026-11-03

### Changed

- Bootstrap updated to v5.3.8

## [4.0.2] - 2026-08-04

### Changed

- CSS modernized (If you have an older browser that can't handle the new CSS, update your browser…)

## [4.0.1] - 2026-07-07

### Added

- Support for Python 3.14

## [4.0.0] - 2026-06-07

> [!IMPORTANT]
>
> **This version needs Alliance Auth v5!**
>
> Please make sure to update your Alliance Auth instance **before** you install this
> version, otherwise an update to Alliance Auth will be pulled in unsupervised.

### Removed

- Support for Alliance Auth v4

## [3.0.0] - 2026-05-06

### Removed

- Support for AAv3 and Bootstrap 3 template fallback
- Unused dependency

### Miscellaneous

- Ready for Alliance Auth v5

## [2.4.1] - 2025-11-04

### Changed

- Some project internal updates and changes

## [2.4.0] - 2025-09-22

### Changed

- Moved asset loading into a template instead of an `auth_hook`. This allows to load the assets only on pages where they are needed.
- Minimum requirements
  - Alliance Auth >= 4.10.0

## [2.3.0] - 2025-07-05

### Added

- Missing `.map` files for the CSS and JS files

### Changed

- Use the new static files manifest storage backend provided by Alliance Auth v4.8.0
- Minimum requirements
  - Alliance Auth >= 4.8.0

## [2.2.0] - 2025-02-03

### Added

- Python 3.13 to the test matrix

### Changed

- Use `django-sri` for hash calculation
- Minimum requirements
  - Alliance Auth >= 4.6.0

## [2.1.0] - 2024-09-09

### Changed

- The minimum required AA version is now 4.3.0
- Moved third party libs into their own directory
- Use new CSS styling for the forum SVG icons

### Removed

- Support for Python 3.8 and Python 3.9

## [2.0.0] - 2024-03-16

> [!NOTE]
>
> **This version needs at least Alliance Auth v4.0.0!**
>
> Please make sure to update your Alliance Auth instance **before**
> you install this version, otherwise, an update to Alliance Auth will
> be pulled in unsupervised.

> [!IMPORTANT]
>
> Configuration change!
>
> See the [Update Information](#update-information-for-aav4) section for the new configuration

### Added

- Compatibility with Alliance Auth 4.0.0

### Removed

- Compatibility with Alliance Auth 3

### Update Information for AAv4

The configuration for the theme has changed. You need to update your `local.py`:

```python
# Slate Theme - https://github.com/ppfeufer/aa-theme-slate
INSTALLED_APPS.insert(0, "aa_theme_slate")

if "aa_theme_slate" in INSTALLED_APPS:
    # Remove all other themes
    # If you want to use Slate as the only theme, you need to remove all other themes.
    # INSTALLED_APPS.remove("allianceauth.theme.darkly")
    # INSTALLED_APPS.remove("allianceauth.theme.flatly")
    # INSTALLED_APPS.remove("allianceauth.theme.materia")

    # If you are using AA-GDPR, you need to remove the Darkly, Flatly and Materia themes
    # added by AA-GDPR as well.
    # if "aagdpr" in INSTALLED_APPS:
    #     INSTALLED_APPS.remove("aagdpr.theme.darkly")
    #     INSTALLED_APPS.remove("aagdpr.theme.flatly")
    #     INSTALLED_APPS.remove("aagdpr.theme.materia")

    INSTALLED_APPS += [
        "aa_theme_slate.theme.slate",
    ]

    # Set Slate Bootstrap Theme for Alliance Auth as the default theme (optional)
    DEFAULT_THEME = "aa_theme_slate.theme.slate.auth_hooks.AaSlateThemeHook"
    DEFAULT_THEME_DARK = "aa_theme_slate.theme.slate.auth_hooks.AaSlateThemeHook"  # Legacy AAv3 user.profile.night_mode=1
```

## [2.0.0-beta.1] - 2024-03-10

> [!NOTE]
>
> **This version needs at least Alliance Auth v4.0.0b2!**
>
> Please make sure to update your Alliance Auth instance **before**
> you install this version, otherwise, an update to Alliance Auth will
> be pulled in unsupervised.

> [!IMPORTANT]
>
> Configuration change!
>
> See the [Update Information](#update-information-for-aav4) section for the new configuration

### Added

- Compatibility with Alliance Auth 4.0.0

### Removed

- Compatibility with Alliance Auth 3

### Update Information for AAv4

The configuration for the theme has changed. You need to update your `local.py`:

```python
# Slate Theme - https://github.com/ppfeufer/aa-theme-slate
INSTALLED_APPS.insert(0, "aa_theme_slate")

if "aa_theme_slate" in INSTALLED_APPS:
    # Remove all other themes
    # If you want to use Slate as the only theme, you need to remove all other themes.
    # INSTALLED_APPS.remove("allianceauth.theme.darkly")
    # INSTALLED_APPS.remove("allianceauth.theme.flatly")
    # INSTALLED_APPS.remove("allianceauth.theme.materia")

    # If you are using AA-GDPR, you need to remove the Darkly, Flatly and Materia themes
    # added by AA-GDPR as well.
    # if "aagdpr" in INSTALLED_APPS:
    #     INSTALLED_APPS.remove("aagdpr.theme.darkly")
    #     INSTALLED_APPS.remove("aagdpr.theme.flatly")
    #     INSTALLED_APPS.remove("aagdpr.theme.materia")

    INSTALLED_APPS += [
        "aa_theme_slate.theme.slate",
    ]

    # Set Slate Bootstrap Theme for Alliance Auth as the default theme (optional)
    DEFAULT_THEME = "aa_theme_slate.theme.slate.auth_hooks.AaSlateThemeHook"
    DEFAULT_THEME_DARK = "aa_theme_slate.theme.slate.auth_hooks.AaSlateThemeHook"  # Legacy AAv3 user.profile.night_mode=1
```

## [1.7.1] - 2023-09-18

> [!NOTE]
>
> **This is the last version compatible with Alliance Auth v3.**

### Fixed

- Moved Bootstrap icon font to the right directory

## [1.7.0] - 2023-09-02

### Changed

- Moved the build process to PEP 621 / pyproject.toml
- Base template for AA 3.6.1 public views
- Minimum requirements
  - Alliance Auth >= 3.6.1

## [1.6.0] - 2022-08-05

### Added

- SVG icons for `aa-forum` v1.12.0

### Changed

- Minimum requirements
  - Alliance Auth >= 2.15.1
  - Python >= 3.8

## [1.5.0] - 2022-08-05

### Changed

- Updates for AA3

## [1.4.0] - 2022-03-02

### Added

- Tests for Python 3.11
- Test suite for AA 3.x and Django 4

### Changed

- Switched to `setup.cfg` as config file, since `setup.py` is deprecated now
- Minimum requirements
  - Alliance Auth >= 2.11.0

### Removed

- Deprecated settings

## [1.3.0] - 2021-11-30

### Changed

- Minimum requirements
  - Python >= 3.7
  - Alliance Auth >= 2.9.3

## [1.2.3] - 2021-11-20

### Fixed

- Django version in `setup.py`

## [1.2.2] - 2021-11-20

### Fixed

- Author in `setup.py`

## [1.2.1] - 2021-10-21

### Changed

- Use SITE_NAME as page title

## [1.2.0] - 2021-10-17

### Changed

- Compatibility for Alliance Auth 2.9.0

## [1.1.0] - 2021-04-19

### Removed

- CSS for dark and light mode, we don't have that with this theme

## [1.0.1] - 2021-04-18

### Fixed

- Some typos

## [1.0.0] - 2021-04-18

### Added

- initial release

<!-- Links to be updated upon release -->

[1.0.0]: https://github.com/ppfeufer/aa-theme-slate/commits/v1.0.0 "v1.0.0"
[1.0.1]: https://github.com/ppfeufer/aa-theme-slate/compare/v1.0.0...v1.0.1 "v1.0.1"
[1.1.0]: https://github.com/ppfeufer/aa-theme-slate/compare/v1.0.1...v1.1.0 "v1.1.0"
[1.2.0]: https://github.com/ppfeufer/aa-theme-slate/compare/v1.1.0...v1.2.0 "v1.2.0"
[1.2.1]: https://github.com/ppfeufer/aa-theme-slate/compare/v1.2.0...v1.2.1 "v1.2.1"
[1.2.2]: https://github.com/ppfeufer/aa-theme-slate/compare/v1.2.1...v1.2.2 "v1.2.2"
[1.2.3]: https://github.com/ppfeufer/aa-theme-slate/compare/v1.2.2...v1.2.3 "v1.2.3"
[1.3.0]: https://github.com/ppfeufer/aa-theme-slate/compare/v1.2.3...v1.3.0 "v1.3.0"
[1.4.0]: https://github.com/ppfeufer/aa-theme-slate/compare/v1.3.0...v1.4.0 "v1.4.0"
[1.5.0]: https://github.com/ppfeufer/aa-theme-slate/compare/v1.4.0...v1.5.0 "v1.5.0"
[1.6.0]: https://github.com/ppfeufer/aa-theme-slate/compare/v1.5.0...v1.6.0 "v1.6.0"
[1.7.0]: https://github.com/ppfeufer/aa-theme-slate/compare/v1.6.0...v1.7.0 "v1.7.0"
[1.7.1]: https://github.com/ppfeufer/aa-theme-slate/compare/v1.7.0...v1.7.1 "v1.7.1"
[2.0.0]: https://github.com/ppfeufer/aa-theme-slate/compare/v1.7.1...v2.0.0 "v2.0.0"
[2.0.0-beta.1]: https://github.com/ppfeufer/aa-theme-slate/compare/v1.7.1...v2.0.0-beta.1 "v2.0.0-beta.1"
[2.1.0]: https://github.com/ppfeufer/aa-theme-slate/compare/v2.0.0...v2.1.0 "v2.1.0"
[2.2.0]: https://github.com/ppfeufer/aa-theme-slate/compare/v2.1.0...v2.2.0 "v2.2.0"
[2.3.0]: https://github.com/ppfeufer/aa-theme-slate/compare/v2.2.0...v2.3.0 "v2.3.0"
[2.4.0]: https://github.com/ppfeufer/aa-theme-slate/compare/v2.3.0...v2.4.0 "v2.4.0"
[2.4.1]: https://github.com/ppfeufer/aa-theme-slate/compare/v2.4.0...v2.4.1 "v2.4.1"
[3.0.0]: https://github.com/ppfeufer/aa-theme-slate/compare/v2.4.1...v3.0.0 "v3.0.0"
[4.0.0]: https://github.com/ppfeufer/aa-theme-slate/compare/v3.0.0...v4.0.0 "v4.0.0"
[4.0.1]: https://github.com/ppfeufer/aa-theme-slate/compare/v4.0.0...v4.0.1 "v4.0.1"
[4.0.2]: https://github.com/ppfeufer/aa-theme-slate/compare/v4.0.1...v4.0.2 "v4.0.2"
[4.1.0]: https://github.com/ppfeufer/aa-theme-slate/compare/v4.0.2...v4.1.0 "v4.1.0"
[4.2.0]: https://github.com/ppfeufer/aa-theme-slate/compare/v4.1.0...v4.2.0 "v4.2.0"
[in development]: https://github.com/ppfeufer/aa-theme-slate/compare/v4.2.0...HEAD "In Development"
[keep a changelog]: http://keepachangelog.com/ "Keep a Changelog"
[semantic versioning]: http://semver.org/ "Semantic Versioning"
