import sys
from datetime import datetime

from PySide6.QtCore import QTimer, Qt
from PySide6.QtGui import QAction, QColor, QFont, QIcon, QPainter, QPixmap
from PySide6.QtWidgets import QApplication, QMenu, QSystemTrayIcon


class WeekTray:
    def __init__(self):
        self.app = QApplication(sys.argv)

        self.app.setApplicationName("WeekTray")
        self.app.setApplicationDisplayName("WeekTray")
        self.app.setOrganizationName("WeekTray")

        self.app.setQuitOnLastWindowClosed(False)

        self.tray = QSystemTrayIcon(self.app)
        self.tray.activated.connect(self.tray_clicked)
       
        # Høyreklikkmeny
        self.menu = QMenu()

        self.week_action = QAction("")
        self.week_action.setEnabled(False)
        self.menu.addAction(self.week_action)

        self.menu.addSeparator()

        self.quit_action = QAction("Avslutt", self.app)
        self.quit_action.triggered.connect(self.app.quit)
        self.menu.addAction(self.quit_action)

        self.tray.setContextMenu(self.menu)
        

        # Oppdater ved oppstart
        self.update_week()

        # Sjekk hvert minutt om dato/uke har endret seg
        self.timer = QTimer()
        self.timer.timeout.connect(self.update_week)
        self.timer.start(60_000)

        self.tray.show()
    def tray_clicked(self, reason):
        if reason == QSystemTrayIcon.ActivationReason.Trigger:
            self.menu.popup(
            self.tray.geometry().bottomLeft()
        )
    def create_week_icon(self, week):
        size = 64
        pixmap = QPixmap(size, size)
        pixmap.fill(Qt.transparent)

        painter = QPainter(pixmap)
        painter.setRenderHint(QPainter.Antialiasing)

        # Mørk bakgrunn
        painter.setBrush(QColor(45, 45, 48))
        painter.setPen(Qt.NoPen)
        painter.drawRoundedRect(2, 2, 60, 60, 12, 12)

        # Hvitt ukenummer
        painter.setPen(QColor(255, 255, 255))

        font = QFont("Segoe UI")
        font.setBold(True)
        font.setPixelSize(34)

        painter.setFont(font)
        painter.drawText(
            pixmap.rect(),
            Qt.AlignCenter,
            str(week)
        )

        painter.end()

        return QIcon(pixmap)
    

    def update_week(self):
        now = datetime.now()
        iso = now.isocalendar()
        week = iso.week

        self.tray.setIcon(self.create_week_icon(week))

        weekdays = [
            "mandag", "tirsdag", "onsdag",
            "torsdag", "fredag", "lørdag", "søndag"
        ]

        months = [
            "januar", "februar", "mars", "april",
            "mai", "juni", "juli", "august",
            "september", "oktober", "november", "desember"
        ]

        tooltip = (
            f"Uke {week}\n"
            f"{weekdays[now.weekday()]} "
            f"{now.day}. {months[now.month - 1]} {now.year}"
        )

        self.tray.setToolTip(tooltip)
        self.week_action.setText(f"Uke {week}")

    def run(self):
        sys.exit(self.app.exec())


if __name__ == "__main__":
    WeekTray().run()