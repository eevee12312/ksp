from PyQt6.QtWidgets import QWidget
from PyQt6.QtGui import QPainter
from PyQt6.QtCore import Qt


class WeaponWidget(QWidget):

    def __init__(self, state):

        super().__init__()

        self.state = state.weapons
        

    def paintEvent(self, event):

        painter = QPainter(self)

        painter.setPen(Qt.GlobalColor.green)

        painter.drawText(
            20,
            40,
            f"Weapon Count: {self.state.weapon_count}"
        )

        painter.drawText(
            20,
            70,
            f"Missile Count: {self.state.missile_count}"
        )

        painter.drawText(
            20,
            70,
            f"Armed: {self.state.armed}"
        )
        for weapon,i in enumerate(self.state.weapons_list,1):
            painter.drawText(
                20,100,f"Weapon {i}#: {weapon}"
            )