# WeekTray

A lightweight Windows tray application that displays the current ISO week number directly in the Windows system tray.

WeekTray was created as a simple solution for having the current week number visible at a glance without opening the Windows calendar.

## Features

- Displays the current ISO week number in the Windows system tray
- Automatically updates when the week changes
- Tooltip shows the current weekday and date
- Simple tray menu with the current week number and exit option
- Can start automatically with Windows
- Standalone Windows executable – Python is not required

## Installation

1. Download the latest release.
2. Extract `WeekTray.exe` to a permanent location, for example:

   `C:\WeekTray\WeekTray.exe`

3. Run `WeekTray.exe`.

If Windows places the week number under the hidden tray icons (`^`), enable WeekTray under:

**Settings → Personalization → Taskbar → Other system tray icons**

## Start with Windows

1. Press `Win + R`.
2. Enter:

   `shell:startup`

3. Create a shortcut to `WeekTray.exe` in the folder that opens.

WeekTray will then start automatically when you sign in to Windows.

## Development

WeekTray is written in Python using PySide6 and packaged as a standalone Windows executable with PyInstaller.

## Version

Current release: **v0.1**

## Copyright

WeekTray © 2026 Øystein Kvisler  
All rights reserved.

This software is intended for personal use. Copying or redistribution requires permission from the copyright holder.