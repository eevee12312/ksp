# telemetry/krpc_client.py

import krpc


class KRPCClient:
    def __init__(self):
        self.conn = None
        self.vessel = None

    def connect(self):
        print("Connecting to KSP...")

        self.conn = krpc.connect(name="ASTRA-COM")

        self.vessel = self.conn.space_center.active_vessel

        print(f"Connected to: {self.vessel.name}")

    def get_connection(self):
        return self.conn

    def get_vessel(self):
        return self.vessel