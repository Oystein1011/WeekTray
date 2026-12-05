# WeekTray Code Signing Policy

**Last updated:** December 5, 2026

## Project Information

WeekTray is a free, open-source Windows application that displays the current ISO week number in the Windows system tray.

- **Project:** WeekTray
- **Maintainer:** Øystein Kvisler
- **Source code:** https://github.com/Oystein1011/WeekTray
- **License:** MIT

## Build and Release Process

WeekTray is developed in Python using PySide6.

Windows executables are built using PyInstaller, and installation packages are created using Inno Setup.

The project uses GitHub Actions to automate the build process.

Build configuration and installer scripts are publicly available in the repository.

Official releases are distributed through GitHub Releases.

## Code Signing

WeekTray is currently distributed without a digital code-signing certificate.

The project intends to use SignPath Foundation for code signing, subject to approval and successful integration.

If approved, code signing will be integrated into the automated release process.

Only builds originating from the official project repository and authorized release workflows will be eligible for signing.

## Security and Responsibilities

The project maintainer is responsible for:

- Reviewing changes before publication.
- Maintaining the build and release configuration.
- Managing repository access and release permissions.
- Investigating reported security issues.
- Preventing unauthorized releases.

Security-related reports should be submitted privately through GitHub's security reporting functionality, if enabled.

## Privacy

WeekTray operates locally and does not collect personal information, use telemetry, or communicate with external services.

See [Privacy Policy](PRIVACY.md) for details.

## SignPath Foundation

The project intends to acknowledge SignPath Foundation in its public documentation if its application is approved.

Until approval, no WeekTray release is represented as digitally signed by SignPath Foundation.

## Policy Changes

Changes to this policy will be maintained in the public GitHub repository.