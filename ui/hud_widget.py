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

            f"G FORCE  : {self.state.g_force:.2f}",

            f"HEADING  : {self.state.heading:.1f}°",

            "===============================",

            f"Skin Temp : {self.state.thermal.max_skin_temp:.1f} K ({self.state.thermal.max_skin_temp_percent:.1%})",
            f"Hottest Part: {self.state.thermal.hottest_part}",
            f"Engine Temp Avg: {self.state.thermal.engine_temp_avg:.1%}"
        ]

        for line in lines:

            painter.drawText(
                20,
                y,
                line
            )

            y += 30