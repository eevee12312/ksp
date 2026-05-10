+------------------------------------------------+
|                  KSP + Mods                    |
|    BDArmory / Interstellar / Stock Physics     |
+-------------------------+----------------------+
                          |
                          | kRPC
                          v
+------------------------------------------------+
|               Telemetry Core Layer             |
|------------------------------------------------|
| Vessel State Manager                           | done | tested
| Flight Data Collector                          | done | tested
| Radar Contact Collector                        | done | tested
| Weapon State Collector                         | done | tested
| Thermal Monitor                                | done | tested | not implemented
+-------------------------+----------------------+
                          |
                          v
+------------------------------------------------+
|                Physics Engine Layer            |
|------------------------------------------------|
| Aero Analysis                                  |
| Thermal Simulation                             |
| Missile Guidance                               |
| Intercept Prediction                           |
| Threat Detection                               |
| Orbital Prediction                             |
+-------------------------+----------------------+
                          |
                          v
+------------------------------------------------+
|                  AI Systems                    |
|------------------------------------------------|
| Threat Prioritization                          |
| Auto Evasion                                   |
| Launch Recommendation                          |
| Combat Assistant                               |
+-------------------------+----------------------+
                          |
                          v
+------------------------------------------------+
|                    UI Layer                    |
|------------------------------------------------|
| Tactical Radar                                 | done | tested
| Flight Instruments                             | done | tested
| Thermal Display                                | 
| Mission Control Dashboard                      |
| Replay Viewer                                  |
+------------------------------------------------+


+--------------------------------------------------------------------------------+
| ASTRA-COM                                              [CONNECTED] [REC]      |
+----------------------+--------------------------------------+------------------+
|                      |                                      |                  |
|                      |                                      |                  |
|      RADAR           |      ARTIFICIAL HORIZON / HUD        |    THERMAL       |
|                      |                                      |                  |
|                      |                                      |                  |
|                      |                                      |                  |
+----------------------+--------------------------------------+------------------+
|                                                                              |
|                          FLIGHT / ENGINE DATA                                |
|                                                                              |
+----------------------+----------------------+-------------------------------+
|   WEAPONS            |   TARGET INFO        |   WARNING / EVENT LOG         |
+----------------------+----------------------+-------------------------------+