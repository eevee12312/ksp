from dataclasses import dataclass, field
from typing import List


@dataclass
class RadarContact:
    name: str
    distance: float
    relative_velocity: float
    bearing: float
    altitude: float
    hostile: bool


@dataclass
class ThermalData:
    max_skin_temp: float
    max_skin_temp_percent: float
    hottest_part: str
    engine_temp_avg: float

@dataclass
class WeaponData:
    weapon_count: int 
    missile_count: int 
    armed: bool 
    weapons_list: list


@dataclass
class VesselState:

    # Flight
    altitude: float = 0.0
    radar_altitude: float = 0.0
    heading: float = 0.0

    speed: float = 0.0
    vertical_speed: float = 0.0
    horizontal_speed: float = 0.0

    mach: float = 0.0
    g_force: float = 0.0


    pitch: float = 0.0
    yaw: float = 0.0
    roll: float = 0.0

    latitude: float = 0.0
    longitude: float = 0.0

    # Orbital
    apoapsis: float = 0.0
    periapsis: float = 0.0

    # Resources
    liquid_fuel: float = 0.0
    oxidizer: float = 0.0
    monopropellant: float = 0.0
    electric_charge: float = 0.0

    # Engine
    throttle: float = 0.0
    thrust: float = 0.0
    available_thrust: float = 0.0
    mass: float = 0.0

    # Thermal
    thermal: ThermalData = field(default_factory=lambda: ThermalData(
        max_skin_temp=0.0,
        max_skin_temp_percent=0.0,
        hottest_part="",
        engine_temp_avg=0.0
    ))

    # Weapons
    weapons: WeaponData = field(
        default_factory=lambda: WeaponData(
            weapon_count=0,
            missile_count=0,
            armed=False,
            weapons_list=[]
        )
    )

    # Radar
    radar_contacts: List[RadarContact] = field(default_factory=list)