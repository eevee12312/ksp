# ui/radar_widget.py

import math

from PyQt6.QtCore import Qt, QTimer
from PyQt6.QtGui import (
    QColor,
    QFont,
    QPainter,
    QPen
)
from PyQt6.QtWidgets import QWidget


class RadarWidget(QWidget):

    def __init__(self, state):

        super().__init__()

        self.state = state

        self.setMinimumSize(500, 500)

        # Radar settings
        self.max_range = 50000  # meters

        self.sweep_angle = 0

        # Refresh timer
        self.timer = QTimer()
        self.timer.timeout.connect(self.animate)
        self.timer.start(16)

    # -------------------------------------------------
    # Animation
    # -------------------------------------------------

    def animate(self):

        self.sweep_angle += 2

        if self.sweep_angle >= 360:
            self.sweep_angle = 0

        self.update()

    # -------------------------------------------------
    # Paint
    # -------------------------------------------------

    def paintEvent(self, event):

        painter = QPainter(self)

        painter.setRenderHint(
            QPainter.RenderHint.Antialiasing
        )

        # -------------------------------------------------
        # Background
        # -------------------------------------------------

        painter.fillRect(
            self.rect(),
            QColor(5, 10, 15)
        )

        w = self.width()
        h = self.height()

        center_x = w // 2
        center_y = h // 2

        radius = min(w, h) // 2 - 30

        # -------------------------------------------------
        # Radar rings
        # -------------------------------------------------

        self.draw_radar_rings(
            painter,
            center_x,
            center_y,
            radius
        )

        # -------------------------------------------------
        # Radar sweep
        # -------------------------------------------------

        self.draw_sweep(
            painter,
            center_x,
            center_y,
            radius
        )

        # -------------------------------------------------
        # Cross lines
        # -------------------------------------------------

        self.draw_crosshair(
            painter,
            center_x,
            center_y,
            radius
        )

        # -------------------------------------------------
        # Contacts
        # -------------------------------------------------

        self.draw_contacts(
            painter,
            center_x,
            center_y,
            radius
        )

        # -------------------------------------------------
        # Center aircraft marker
        # -------------------------------------------------

        self.draw_center_marker(
            painter,
            center_x,
            center_y
        )

        # -------------------------------------------------
        # HUD text
        # -------------------------------------------------

        self.draw_hud_text(
            painter
        )

    # -------------------------------------------------
    # Radar Rings
    # -------------------------------------------------

    def draw_radar_rings(
        self,
        painter,
        cx,
        cy,
        radius
    ):

        pen = QPen(QColor(0, 255, 120, 120))
        pen.setWidth(2)

        painter.setPen(pen)

        for i in range(1, 5):

            r = radius * i / 4

            painter.drawEllipse(
                int(cx - r),
                int(cy - r),
                int(r * 2),
                int(r * 2)
            )

    # -------------------------------------------------
    # Crosshair
    # -------------------------------------------------

    def draw_crosshair(
        self,
        painter,
        cx,
        cy,
        radius
    ):

        pen = QPen(QColor(0, 255, 120, 100))
        pen.setWidth(1)

        painter.setPen(pen)

        painter.drawLine(
            cx - radius,
            cy,
            cx + radius,
            cy
        )

        painter.drawLine(
            cx,
            cy - radius,
            cx,
            cy + radius
        )

    # -------------------------------------------------
    # Sweep
    # -------------------------------------------------

    def draw_sweep(
        self,
        painter,
        cx,
        cy,
        radius
    ):

        angle_rad = math.radians(self.sweep_angle - 90)

        end_x = cx + math.cos(angle_rad) * radius
        end_y = cy + math.sin(angle_rad) * radius

        pen = QPen(QColor(0, 255, 120, 200))
        pen.setWidth(3)

        painter.setPen(pen)

        painter.drawLine(
            cx,
            cy,
            int(end_x),
            int(end_y)
        )

    # -------------------------------------------------
    # Contacts
    # -------------------------------------------------

    def draw_contacts(
        self,
        painter,
        cx,
        cy,
        radius
    ):

        contacts = self.state.radar_contacts

        for contact in contacts:

            normalized_distance = (
                contact.distance / self.max_range
            )

            if normalized_distance > 1:
                continue

            contact_radius = normalized_distance * radius

            angle = math.radians(
                contact.bearing - 90
            )

            x = cx + math.cos(angle) * contact_radius
            y = cy + math.sin(angle) * contact_radius

            # -----------------------------
            # Hostile / Friendly Color
            # -----------------------------

            if contact.hostile:

                color = QColor(255, 60, 60)

            else:

                color = QColor(100, 220, 255)

            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(color)

            # -----------------------------
            # Contact Dot
            # -----------------------------

            painter.drawEllipse(
                int(x - 5),
                int(y - 5),
                10,
                10
            )

            # -----------------------------
            # Contact Text
            # -----------------------------

            painter.setPen(color)

            painter.setFont(
                QFont(
                    "Consolas",
                    8
                )
            )

            painter.drawText(
                int(x + 8),
                int(y - 8),
                contact.name
            )

            painter.drawText(
                int(x + 8),
                int(y + 6),
                f"{contact.distance/1000:.1f}km"
            )

    # -------------------------------------------------
    # Center Marker
    # -------------------------------------------------

    def draw_center_marker(
        self,
        painter,
        cx,
        cy
    ):

        painter.setPen(
            QPen(
                QColor(255, 255, 255),
                2
            )
        )

        painter.drawEllipse(
            cx - 8,
            cy - 8,
            16,
            16
        )

        painter.drawLine(
            cx - 15,
            cy,
            cx + 15,
            cy
        )

        painter.drawLine(
            cx,
            cy - 15,
            cx,
            cy + 15
        )

    # -------------------------------------------------
    # HUD Text
    # -------------------------------------------------

    def draw_hud_text(
        self,
        painter
    ):

        painter.setPen(
            QColor(0, 255, 120)
        )

        painter.setFont(
            QFont(
                "Consolas",
                10
            )
        )

        altitude = self.state.altitude
        speed = self.state.speed
        mach = self.state.mach

        contacts = len(
            self.state.radar_contacts
        )

        text = [
            "ASTRA-COM TACTICAL RADAR",
            "",
            f"ALTITUDE : {altitude:.0f} m",
            f"SPEED    : {speed:.1f} m/s",
            f"MACH     : {mach:.2f}",
            "",
            f"CONTACTS : {contacts}",
            f"RANGE    : {self.max_range/1000:.0f} km"
        ]

        y = 25

        for line in text:

            painter.drawText(
                15,
                y,
                line
            )

            y += 18