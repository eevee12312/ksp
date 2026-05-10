class FlightCollector:
    def __init__(self, vessel, state):

        self.vessel = vessel
        self.state = state

        self.flight = vessel.flight()

    def update(self):

        flight = self.flight

        # Altitude
        self.state.altitude = flight.mean_altitude
        self.state.radar_altitude = flight.surface_altitude
        self.state.heading = flight.heading

        # Speed
        self.state.speed = flight.true_air_speed
        self.state.vertical_speed = flight.vertical_speed
        self.state.horizontal_speed = flight.horizontal_speed

        # Orientation
        self.state.pitch = flight.pitch
        self.state.yaw = flight.heading
        self.state.roll = flight.roll

        # Aerodynamics
        self.state.mach = flight.mach
        self.state.g_force = flight.g_force


        # Coordinates
        self.state.latitude = flight.latitude
        self.state.longitude = flight.longitude

        # Orbit
        self.state.apoapsis = self.vessel.orbit.apoapsis_altitude
        self.state.periapsis = self.vessel.orbit.periapsis_altitude

        # Resources
        resources = self.vessel.resources

        self.state.liquid_fuel = resources.amount("LiquidFuel")
        self.state.oxidizer = resources.amount("Oxidizer")
        self.state.monopropellant = resources.amount("MonoPropellant")
        self.state.electric_charge = resources.amount("ElectricCharge")

        # Engines
        self.state.throttle = self.vessel.control.throttle
        self.state.thrust = self.vessel.thrust
        self.state.available_thrust = self.vessel.available_thrust

        # Mass
        self.state.mass = self.vessel.mass