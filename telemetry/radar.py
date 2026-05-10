import math

from telemetry.vessel_state import RadarContact


class RadarCollector:

    def __init__(self, conn, vessel, state, max_range=50000):

        self.conn = conn
        self.vessel = vessel
        self.state = state

        self.max_range = max_range

    def update(self):

        contacts = []

        body_ref = self.vessel.orbit.body.reference_frame

        own_position = self.vessel.position(body_ref)
        own_velocity = self.vessel.velocity(body_ref)

        for target in self.conn.space_center.vessels:

            if target == self.vessel:
                continue

            try:

                target_position = target.position(body_ref)
                target_velocity = target.velocity(body_ref)

                dx = target_position[0] - own_position[0]
                dy = target_position[1] - own_position[1]
                dz = target_position[2] - own_position[2]

                distance = math.sqrt(dx**2 + dy**2 + dz**2)

                if distance > self.max_range:
                    continue

                relative_velocity = math.sqrt(
                    (target_velocity[0] - own_velocity[0])**2 +
                    (target_velocity[1] - own_velocity[1])**2 +
                    (target_velocity[2] - own_velocity[2])**2
                )

                bearing = math.degrees(math.atan2(dx, dz))
                bearing = (bearing + 360) % 360

                hostile = self.is_hostile(target)

                contact = RadarContact(
                    name=target.name,
                    distance=distance,
                    relative_velocity=relative_velocity,
                    bearing=bearing,
                    altitude=target.flight().mean_altitude,
                    hostile=hostile
                )

                contacts.append(contact)

            except Exception as e:
                print(f"Radar error with {target.name}: {e}")

        contacts.sort(key=lambda c: c.distance)

        self.state.radar_contacts = contacts

    def is_hostile(self, vessel):

        hostile_keywords = [
            "enemy",
            "missile",
            "fighter",
            "drone"
        ]

        vessel_name = vessel.name.lower()

        for keyword in hostile_keywords:
            if keyword in vessel_name:
                return True

        return False