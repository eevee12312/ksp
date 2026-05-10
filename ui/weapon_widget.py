from PyQt6.QtWidgets import QWidget
from PyQt6.QtGui import QPainter
from PyQt6.QtCore import Qt


class WeaponWidget(QWidget):

    def __init__(self, state):

        super().__init__()

        self.state = state
        

    def paintEvent(self, event):

        painter = QPainter(self)

        painter.setPen(Qt.GlobalColor.green)
        if self.state.weapons:

            painter.drawText(
                20,
                40,
                f"Weapon Count: {self.state.weapons.missile_count}"
            )

            painter.drawText(
                20,
                70,
                f"Missile Count: {self.state.weapons.missile_count}"
            )

            painter.drawText(
                20,
                80,
                f"Armed: {self.state.weapons.armed}"
            )
            for weapon in self.state.weapons.weapons_list:
                painter.drawText(
                    20,100,f"Weapon: {weapon}"
                )