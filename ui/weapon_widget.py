# ui/weapon_widget.py

from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import (
    QColor,
    QFont,
    QPainter,
    QPen
)
from PyQt6.QtWidgets import QWidget


class WeaponWidget(QWidget):

    def __init__(self, state):

        super().__init__()

        self.state = state

        self.setMinimumSize(350, 300)

        # Refresh timer
        self.timer = QTimer()

        self.timer.timeout.connect(
            self.refresh
        )

        self.timer.start(16)

    # -------------------------------------------------
    # Refresh
    # -------------------------------------------------

    def refresh(self):

        self.update()

    # -------------------------------------------------
    # Paint Event
    # -------------------------------------------------

    def paintEvent(self, event):

        painter = QPainter(self)

        painter.setRenderHint(
            QPainter.RenderHint.Antialiasing
        )

        # Background
        painter.fillRect(
            self.rect(),
            QColor(8, 8, 8)
        )

        w = self.width()
        h = self.height()

        # -------------------------------------------------
        # Border
        # -------------------------------------------------

        border_pen = QPen(
            QColor(0, 255, 120),
            2
        )

        painter.setPen(border_pen)

        painter.drawRect(
            5,
            5,
            w - 10,
            h - 10
        )

        # -------------------------------------------------
        # Title
        # -------------------------------------------------

        painter.setPen(
            QColor(0, 255, 120)
        )

        painter.setFont(
            QFont(
                "Consolas",
                14,
                QFont.Weight.Bold
            )
        )

        painter.drawText(
            20,
            35,
            "WEAPON CONTROL"
        )

        # -------------------------------------------------
        # Weapon Data
        # -------------------------------------------------

        weapons = self.state.weapons

        painter.setFont(
            QFont(
                "Consolas",
                11
            )
        )

        y = 80

        # Weapon count
        painter.drawText(
            20,
            y,
            f"TOTAL WEAPONS : {weapons.weapon_count}"
        )

        y += 30

        # Missile count
        painter.drawText(
            20,
            y,
            f"MISSILES       : {weapons.missile_count}"
        )

        y += 30

        # Armed state
        if weapons.armed:

            armed_color = QColor(
                255,
                80,
                80
            )

            armed_text = "ARMED"

        else:

            armed_color = QColor(
                100,
                255,
                100
            )

            armed_text = "SAFE"

        painter.setPen(armed_color)

        painter.drawText(
            20,
            y,
            f"STATUS         : {armed_text}"
        )

        y += 50

        # -------------------------------------------------
        # Divider
        # -------------------------------------------------

        painter.setPen(
            QPen(
                QColor(0, 255, 120, 120),
                1
            )
        )

        painter.drawLine(
            20,
            y,
            w - 20,
            y
        )

        y += 30

        # -------------------------------------------------
        # Weapon List Title
        # -------------------------------------------------

        painter.setPen(
            QColor(0, 255, 120)
        )

        painter.setFont(
            QFont(
                "Consolas",
                12,
                QFont.Weight.Bold
            )
        )

        painter.drawText(
            20,
            y,
            "LOADOUT"
        )

        y += 30

        # -------------------------------------------------
        # Weapon List
        # -------------------------------------------------

        painter.setFont(
            QFont(
                "Consolas",
                10
            )
        )

        if not weapons.weapons_list:

            painter.setPen(
                QColor(150, 150, 150)
            )

            painter.drawText(
                20,
                y,
                "NO WEAPONS DETECTED"
            )

        else:

            for weapon in weapons.weapons_list:

                # Determine weapon type color
                weapon_lower = weapon.lower()

                if "missile" in weapon_lower:

                    color = QColor(
                        255,
                        80,
                        80
                    )

                elif (
                    "bomb" in weapon_lower
                ):

                    color = QColor(
                        255,
                        180,
                        50
                    )

                elif (
                    "gun" in weapon_lower or
                    "cannon" in weapon_lower
                ):

                    color = QColor(
                        100,
                        220,
                        255
                    )

                else:

                    color = QColor(
                        200,
                        200,
                        200
                    )

                painter.setPen(color)

                # Weapon indicator square
                painter.fillRect(
                    20,
                    y - 10,
                    10,
                    10,
                    color
                )

                # Weapon name
                painter.drawText(
                    40,
                    y,
                    weapon
                )

                y += 25

                # Stop overflow
                if y > h - 20:
                    break

        # -------------------------------------------------
        # Bottom Status Bar
        # -------------------------------------------------

        painter.setPen(
            QColor(0, 255, 120)
        )

        painter.setFont(
            QFont(
                "Consolas",
                9
            )
        )

        painter.drawText(
            20,
            h - 15,
            "ASTRA-COM WEAPONS SYSTEM"
        )