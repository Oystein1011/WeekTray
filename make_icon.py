from PySide6.QtGui import QColor, QFont, QPainter, QPixmap
from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication
from PIL import Image
import sys

app = QApplication(sys.argv)

size = 256
pixmap = QPixmap(size, size)
pixmap.fill(Qt.transparent)

painter = QPainter(pixmap)
painter.setRenderHint(QPainter.Antialiasing)

# Mørk, avrundet bakgrunn
painter.setBrush(QColor(45, 45, 48))
painter.setPen(Qt.NoPen)
painter.drawRoundedRect(8, 8, 240, 240, 48, 48)

# Hvit W
painter.setPen(QColor(255, 255, 255))

font = QFont("Segoe UI")
font.setBold(True)
font.setPixelSize(150)

painter.setFont(font)
painter.drawText(
    pixmap.rect(),
    Qt.AlignCenter,
    "W"
)

painter.end()

pixmap.save("weektray.png")

img = Image.open("weektray.png")
img.save(
    "weektray.ico",
    format="ICO",
    sizes=[
        (16, 16),
        (24, 24),
        (32, 32),
        (48, 48),
        (64, 64),
        (128, 128),
        (256, 256)
    ]
)

print("weektray.png og weektray.ico opprettet")