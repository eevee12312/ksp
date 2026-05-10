from PyQt6.QtWidgets import QWidget
from PyQt6.QtGui import QPainter
from PyQt6.QtCore import Qt


class HUDWidget(QWidget):

    def __init__(self, state):

        super().__init__()

        self.state = state

    def paintEvent(self, event):

        painter = QPainter(self)

        painter.setPen(Qt.GlobalColor.green)

        painter.drawText(
            20,
            40,
            f"ALT: {self.state.altitude:.0f}m"
        )

        painter.drawText(
            20,
            70,
            f"SPD: {self.state.speed:.1f}m/s"
        )

        painter.drawText(
            20,
            100,
            f"MACH: {self.state.mach:.2f}"
        )