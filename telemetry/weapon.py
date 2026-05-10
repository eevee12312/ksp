from telemetry.vessel_state import WeaponData


class WeaponCollector:

    def __init__(self, vessel, state):

        self.vessel = vessel
        self.state = state

    def update(self):

        weapon_count = 0
        missile_count = 0
        weapons_list=[]

        for part in self.vessel.parts.all:

            name = part.title.lower()

            if "missile" in name and "rail" not in name:
                missile_count += 1

            if (
                "gun" in name or
                "cannon" in name or
                "missile" in name or
                "bomb" in name and "rail" not in name
            ):
                weapon_count += 1
                weapons_list.append(name)

        armed = weapon_count > 0

        self.state.weapons = WeaponData(
            weapon_count=weapon_count,
            missile_count=missile_count,
            armed=armed,
            weapons_list=weapons_list
        )
