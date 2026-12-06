# WeekTray Privacy Policy

**Last updated:** December 6, 2026

## Overview

WeekTray is a lightweight Windows application that displays the current ISO week number in the Windows system tray.

The Windows application operates entirely locally and does not collect or transmit personal information.

The official WeekTray website uses optional Google Analytics to understand website traffic, subject to visitor consent.

This policy explains the difference between the application and the website.

## Windows Application – Data Collection

The WeekTray Windows application does not collect, store, transmit, or share personal information.

The application does not use:

- Analytics or telemetry
- Tracking technologies
- User accounts
- Network connections
- External services

## Windows Application – Local Operation

WeekTray uses the local system date provided by Windows to calculate and display the current ISO week number.

The application does not require an internet connection.

If automatic startup is enabled during installation, WeekTray registers a startup entry in the current user's Windows registry. This setting is removed when the application is uninstalled.

## Website Analytics

The official WeekTray website is hosted at:

https://oystein1011.github.io/WeekTray/

The website offers optional Google Analytics 4 (GA4) to help understand website usage.

When a visitor accepts analytics, Google Analytics may process information including:

- Pages visited and interactions with the website
- Approximate geographic location
- Browser, device and operating system information
- Visit and engagement information
- Clicks on links leading to external websites

Google Analytics may use cookies or similar technologies and process technical information, including IP addresses, to provide these statistics. The website disables Google signals and advertising personalization in its tag configuration. What is collected also depends on the GA property and enhanced measurement settings managed in Google's administration interface.

Analytics is not loaded unless the visitor explicitly accepts it.

Visitors can reject analytics without losing access to the website or software downloads.

## Analytics Consent

When visiting the website, users can choose to accept or reject optional analytics.

The preference is stored in localStorage under `weektray-analytics-consent` for this browser and origin, without a built-in expiry. It is not shared between browsers or devices. Clearing browser storage normally removes the preference and asks you again on a fresh visit. An open website tab that receives a storage-clearing event treats it as withdrawal and attempts to save a rejection. If storage is blocked or unavailable, acceptance applies to the current page only and you may be asked again on the next visit. With JavaScript disabled, or in older browsers without the required dialog support, analytics remains off.

Visitors can reopen **Privacy settings** at the bottom of the website to change their preference. Accept and Reject have the same presentation. Closing the dialog or pressing Escape leaves the current preference unchanged; on a first visit, analytics remains off.

Choose **Reject analytics** to withdraw consent. The website immediately sets Google's measurement-specific disable flag, removes accessible analytics cookies, and reloads the page if the analytics script was loaded. A stored rejection prevents future loading. Other open website tabs respond to browser storage changes when the browser delivers them; suspended tabs may not respond immediately. If the browser cannot save the rejection, a `weektray-analytics=off` URL parameter keeps analytics disabled across that reload. Keep that parameter to retain this fallback when storage is unavailable.

New GA cookies use the `weektray` prefix (for example, `weektray_ga` and `weektray_ga_LZ5RK17EEG`), are scoped to this website's project path and hostname, and use Secure and SameSite=Lax attributes. Google controls cookie lifetimes subject to browser restrictions; its default GA cookie lifetime is up to two years and may be renewed on visits. Rejection also attempts to remove accessible legacy `_ga` and `_ga_LZ5RK17EEG` cookies at applicable paths and domains. A legacy `_ga` cookie at the hostname root may have been shared by other projects on the same hostname, so removing it can reset their analytics identifier as well. Unrelated cookie names are left alone.

JavaScript cannot remove HttpOnly cookies, cookies on Google's or other origins, or cookies outside paths accessible to this page. Withdrawal cannot recall requests already sent or reliably cancel requests already in flight. Previously collected information may remain subject to Google's retention and deletion settings; withdrawal does not itself request deletion from Google.

Saving or rejecting a preference does not contact Google. The website does not load Google's tag or send consent-mode pings before acceptance. After acceptance, Google receives analytics requests, which necessarily indicate that collection is enabled.

## Third-Party Services

The WeekTray Windows application does not communicate with third-party services.

The website uses the following external services:

**GitHub**

GitHub hosts the source code, website and software releases. GitHub's own privacy policies apply when visiting GitHub-hosted pages or downloading releases.

**Google Analytics**

Google Analytics is provided by Google and is only activated after visitor consent.

Information collected through Google Analytics is processed according to Google's applicable terms and privacy policies.

Google's privacy policy:

https://policies.google.com/privacy

## Contact

Privacy or security-related questions can be submitted through the official GitHub repository:

https://github.com/Oystein1011/WeekTray

## Changes to This Policy

Any changes to this privacy policy will be published in the project's GitHub repository.
