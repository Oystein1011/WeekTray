# WeekTray

A lightweight Windows tray application that displays the current ISO week number directly in the Windows system tray.

WeekTray was created as a simple solution for having the current week number visible at a glance without opening the Windows calendar.

## Features

- Displays the current ISO week number in the Windows system tray
- Automatically updates when the week changes
- Tooltip shows the current weekday and date
- Simple tray menu with the current week number and exit option
- Optional automatic startup with Windows
- Standalone Windows application – Python is not required
- Easy installation and uninstallation

## Installation

1. Download `WeekTray-Setup-v0.2.0.exe` from the [GitHub Releases](https://github.com/Oystein1011/WeekTray/releases) page.
2. Run the installer.
3. Follow the installation wizard.
4. Choose whether WeekTray should start automatically with Windows.
5. Finish the installation.

WeekTray will launch after installation if the launch option is selected.

No administrator privileges or Python installation are required.

### Show WeekTray next to the clock

Windows may initially place WeekTray among the hidden system tray icons (`^`).

To keep the week number visible:

1. Open **Windows Settings → Personalization → Taskbar**.
2. Expand **Other system tray icons**.
3. Enable **WeekTray**.

Alternatively, drag the WeekTray icon from the hidden icons menu to the taskbar next to the clock.

Windows will normally remember your preference.

The installer also includes installation guidance in Norwegian and English.

## Automatic startup

During installation, you can enable **Start WeekTray automatically with Windows**.

When enabled, WeekTray starts automatically when you sign in to Windows.

## Uninstallation

WeekTray can be removed through:

**Windows Settings → Apps → Installed apps → WeekTray → Uninstall**

The uninstaller removes the installed application files and its automatic startup registry entry.

## Windows SmartScreen

Because WeekTray is currently distributed without a digital code-signing certificate, Windows SmartScreen may display a warning when launching the installer.

Only download WeekTray from the official GitHub repository.

## Development

WeekTray is written in Python using PySide6 and packaged as a standalone Windows executable with PyInstaller.

The Windows installer is built using Inno Setup.

## Version

Current release: **v0.2.0**

## License

WeekTray is released under the MIT License.

Copyright (c) 2026 Øystein Kvisler.

See the [LICENSE](LICENSE) file for the full license terms.