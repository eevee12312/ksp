from PyQt6.QtWidgets import (
    QWidget,
    QHBoxLayout
)

from ui.hud_widget import HUDWidget
from ui.radar_widget import RadarWidget
#from ui.weapon_widget import WeaponWidget

class Dashboard(QWidget):

    def __init__(self, state):

        super().__init__()

        self.state = state

        layout = QHBoxLayout()

        self.hud = HUDWidget(state)
        self.radar = RadarWidget(state)
        #self.weapon=WeaponWidget(state)

        layout.addWidget(self.hud)
        layout.addWidget(self.radar)
        #layout.addWidget(self.weapon)

        self.setLayout(layout)