import sys
import time
import threading

from PyQt6.QtWidgets import QApplication

from telemetry.krpc_client import KRPCClient
from telemetry.vessel_state import VesselState

from telemetry.flight import FlightCollector
from telemetry.radar import RadarCollector
from telemetry.thermal import ThermalCollector
from telemetry.weapon import WeaponCollector

from ui.dashboard import Dashboard



class BackendLoop:

    def __init__(self, state, vessel, conn):

        self.state = state
        self.vessel = vessel
        self.conn = conn

        # Telemetry systems
        self.flight = FlightCollector(vessel, state)
        self.radar = RadarCollector(conn, vessel, state)
        self.thermal = ThermalCollector(vessel, state)
        self.weapons = WeaponCollector(vessel, state)

        self.running = True

    def run(self):

        while self.running:

            # -----------------------------
            # UPDATE ALL TELEMETRY SYSTEMS
            # -----------------------------

            self.flight.update()
            self.radar.update()
            self.thermal.update()
            self.weapons.update()




            time.sleep(0.05)


def main():


    client = KRPCClient()
    client.connect()

    conn = client.get_connection()
    vessel = client.get_vessel()



    state = VesselState()



    backend = BackendLoop(state, vessel, conn)

    backend_thread = threading.Thread(
        target=backend.run,
        daemon=True
    )

    backend_thread.start()



    app = QApplication(sys.argv)
    dashboard = Dashboard(state)
    dashboard.setWindowTitle("ASTRA-COM")
    dashboard.resize(1400, 800)
    dashboard.show()



    sys.exit(app.exec())



if __name__ == "__main__":
    main()