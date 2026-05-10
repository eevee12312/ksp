from telemetry.vessel_state import ThermalData


class ThermalCollector:

    def __init__(self, vessel, state):

        self.vessel = vessel
        self.state = state

    def update(self):

        hottest_part = None

        max_temp = 0.0
        max_temp_percent = 0.0
        engine_temp_avg = 0.0
        engine_count = 0


        for part in self.vessel.parts.all:

            try:

                skin_temp = part.skin_temperature
                max_skin_temp = part.max_skin_temperature

                temp_percent = skin_temp / max_skin_temp
                if "rocket" in part.title.lower() or "engine" in part.title.lower():
                    engine_temp_avg += temp_percent
                    engine_count += 1

                if skin_temp > max_temp:

                    max_temp = skin_temp
                    max_temp_percent = temp_percent
                    hottest_part = part.title

            except:
                continue

        self.state.thermal = ThermalData(
            max_skin_temp=max_temp,
            max_skin_temp_percent=max_temp_percent,
            hottest_part=hottest_part,
            engine_temp_avg=engine_temp_avg / engine_count if engine_count > 0 else 0
        )