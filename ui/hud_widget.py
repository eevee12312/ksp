from PyQt6.QtWidgets import QWidget
from PyQt6.QtGui import (
    QPainter,
    QColor,
    QFont
)
from PyQt6.QtCore import Qt, QTimer


class HUDWidget(QWidget):

    def __init__(self, state):

        super().__init__()

        self.state = state

        self.timer = QTimer()
        self.timer.timeout.connect(self.refresh)
        self.timer.start(16)

    def refresh(self):

        self.update()

    def paintEvent(self, event):

        painter = QPainter(self)

        painter.fillRect(
            self.rect(),
            QColor(10, 10, 10)
        )

        painter.setPen(
            QColor(0, 255, 120)
        )

        painter.setFont(
            QFont("Consolas", 14)
        )

        y = 40

        lines = [

            f"ALTITUDE : {self.state.altitude:.0f} m",

            f"SPEED    : {self.state.speed:.1f} m/s",

            f"MACH     : {self.state.mach:.2f}",

            f"PITCH    : {self.state.pitch:.1f}",

            f"ROLL     : {self.state.roll:.1f}",

            f"G FORCE  : {self.state.g_force:.2f}"

        ]

        for line in lines:

            painter.drawText(
                20,
                y,
                line
            )

            y += 30