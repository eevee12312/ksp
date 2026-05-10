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


# -------------------------------------------------
# BACKEND UPDATE LOOP
# -------------------------------------------------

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
            

            # -----------------------------
            # backend tick rate (20 Hz)
            # -----------------------------

            time.sleep(0.05)


# -------------------------------------------------
# MAIN
# -------------------------------------------------

def main():

    # -----------------------------
    # CONNECT TO KSP (kRPC)
    # -----------------------------

    client = KRPCClient()
    client.connect()

    conn = client.get_connection()
    vessel = client.get_vessel()

    # -----------------------------
    # SHARED STATE OBJECT
    # -----------------------------

    state = VesselState()
    print(dir(state))

    # -----------------------------
    # START BACKEND THREAD
    # -----------------------------

    backend = BackendLoop(state, vessel, conn)

    backend_thread = threading.Thread(
        target=backend.run,
        daemon=True
    )

    backend_thread.start()

    # -----------------------------
    # START UI
    # -----------------------------

    app = QApplication(sys.argv)

    dashboard = Dashboard(state)
    dashboard.setWindowTitle("ASTRA-COM")
    dashboard.resize(1400, 800)
    dashboard.show()

    # -----------------------------
    # UI LOOP
    # -----------------------------

    sys.exit(app.exec())


# -------------------------------------------------
# ENTRY POINT
# -------------------------------------------------

if __name__ == "__main__":
    main()