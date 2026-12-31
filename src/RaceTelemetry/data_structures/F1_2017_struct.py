from __future__ import annotations
from collections.abc import Callable
from . import _dataTypes
from enum import IntEnum


class DataTypes:
    STRUCTURE = _dataTypes.STRUCTURE
    UNION = _dataTypes.UNION
    
    SIGNED_INT8 = _dataTypes.SIGNED_INT8
    SIGNED_INT16 = _dataTypes.SIGNED_INT16
    
    UNSIGNED_INT8 = _dataTypes.UNSIGNED_UINT8      # 1 byte 
    UNSIGNED_INT16 = _dataTypes.UNSIGNED_UINT16
    UNSIGNED_INT32 = _dataTypes.UNSIGNED_UINT32
    UNSIGNED_INT64 = _dataTypes.UNSIGNED_UINT64
    
    FLOAT = _dataTypes.FLOAT
    CHAR = _dataTypes.CHAR
    DOUBLE = _dataTypes.DOUBLE
    
    BYTE = _dataTypes.SIGNED_BYTE


### * Enums

class TRACK_ID(IntEnum):
    Melbourne = 0
    Sepang = 1
    Shanghai = 2
    Sakhir_Bahrain = 3
    Catalunya = 4
    Monaco = 5
    Montreal = 6
    Silverstone = 7
    Hockenheim = 8
    Hungaroring = 9
    Spa = 10
    Monza = 11
    Singapore = 12
    Suzuka = 13
    Abu_Dhabi = 14
    Texas = 15
    Brazil = 16
    Austria = 17
    Sochi = 18
    Mexico = 19
    Baka_Azerbaijan = 20
    Sakhir_Short = 21
    Silverstone_Short = 22
    Texas_Short = 23
    Suzuka_Short = 24

class TEAM_ID(IntEnum):
    RedBull = 0
    Ferrari = 1
    McLaren = 2
    Renault = 3
    Mercedes = 4
    Sauber = 5
    Force_India = 6
    Williams = 7
    Toro_Rosso = 8
    Haas = 11

class CLASSIC_TEAM_ID(IntEnum):
    Williams_1992 = 0
    McLaren_1988 = 1
    McLaren_2008 = 2
    Ferrari_2004 = 3
    Ferrari_1995 = 4
    Ferrari_2007 = 5
    McLaren_1998 = 6
    Williams_1996 = 7
    Renault_2006 = 8
    Ferrari_2002 = 10
    Redbull_2010 = 11
    McLaren_1991 = 12

class DRIVER_ID(IntEnum):
    Sebastian_Vettel = 0
    Daniil_Kvyat = 1
    Fernando_Alonso = 2
    Felipe_Massa = 3
    Sergio_Perez = 5
    Kimi_Räikkönen = 6
    Romain_Grosjean = 7
    Lewis_Hamilton = 9
    Nico_Hulkenberg = 10
    Kevin_Magnussen = 14
    Valtteri_Bottas = 15
    Daniel_Ricciardo = 16
    Marcus_Ericsson = 18
    Jolyon_Palmer = 20
    Max_Verstappen = 22
    Carlos_Sainz_Jr = 23
    Pascal_Wehrlein = 31
    Esteban_Ocon = 33
    Stoffel_Vandoorne = 34
    Lance_Stroll = 35

class CLASSIC_DRIVER_ID(IntEnum):
    Klimek_Michalski = 0
    Martin_Giles = 1
    Igor_Correia = 2
    Sophie_Levasseur = 3
    Alain_Forest = 4
    Santiago_Moreno = 5
    Esto_Saari = 6
    Peter_Belousov = 7
    Lars_Kaufmann = 8
    Yasar_Atiyeh = 9
    Howard_Clarke = 10
    Marie_Laursen = 14
    Benjamin_Coppens = 15
    Alex_Murray = 16
    Callisto_Calabresi = 18
    Jay_Letourneau = 20
    Naota_Izum = 22
    Arron_Barnes = 23
    Jonas_Schiffer = 24
    Flavio_Nieves = 31
    Noah_Visser = 32
    Gert_Waldmuller = 33
    Julian_Quesada = 34
    Lucas_Roth = 68


### * Data Structure

# 1289 bytes

class CarUDPData(DataTypes.STRUCTURE):
    _pack_ = 1 # !!REQUIRED - is required or error occurs - Buffer size too small
    _enums_: dict[type, tuple[str, ...]] = { # ! might be swappable with classic teams/drivers
        TEAM_ID: ("m_teamId",),
        DRIVER_ID: ("m_driverId",),
    }
    _fields_ = [
        ("m_worldPosition",         DataTypes.FLOAT * 3),     # world co-ordinates of vehicle
        ("m_lastLapTime",           DataTypes.FLOAT),
        ("m_currentLapTime",        DataTypes.FLOAT),
        ("m_bestLapTime",           DataTypes.FLOAT),
        ("m_sector1Time",           DataTypes.FLOAT),
        ("m_sector2Time",           DataTypes.FLOAT),
        ("m_lapDistance",           DataTypes.FLOAT),
        ("m_driverId",              DataTypes.BYTE),
        ("m_teamId",                DataTypes.BYTE),
        ("m_carPosition",           DataTypes.BYTE),          # track positions of vehicle
        ("m_currentLapNum",         DataTypes.BYTE),
        ("m_tyreCompound",          DataTypes.BYTE),          # compound of tyre – 0 = ultra soft, 1 = super soft, 2 = soft, 3 = medium, 4 = hard, 5 = inter, 6 = wet
        ("m_inPits",                DataTypes.BYTE),          # 0 = none, 1 = pitting, 2 = in pit area
        ("m_sector",                DataTypes.BYTE),          # 0 = sector1, 1 = sector2, 2 = sector3
        ("m_currentLapInvalid",     DataTypes.BYTE),          # current lap invalid - 0 = valid, 1 = invalid
        ("m_penalties",             DataTypes.BYTE),          # accumulated time penalties in seconds to be added
    ]


class UDPPacket(DataTypes.STRUCTURE):
    _pack_ = 1 # !!REQUIRED - is required or error occurs - Buffer size too small
    _array_counts_ = {
        "m_car_data": "m_num_cars",
    }
    _fields_ = [
        ("m_time",                      DataTypes.FLOAT),
        ("m_lapTime",                   DataTypes.FLOAT),
        ("m_lapDistance",               DataTypes.FLOAT),
        ("m_totalDistance",             DataTypes.FLOAT),
        ("m_x",                         DataTypes.FLOAT),         # World space position
        ("m_y",                         DataTypes.FLOAT),         # World space position
        ("m_z",                         DataTypes.FLOAT),         # World space position
        ("m_speed",                     DataTypes.FLOAT),         # Speed of car in MPH
        ("m_xv",                        DataTypes.FLOAT),         # Velocity in world space
        ("m_yv",                        DataTypes.FLOAT),         # Velocity in world space
        ("m_zv",                        DataTypes.FLOAT),         # Velocity in world space
        ("m_xr",                        DataTypes.FLOAT),         # World space right direction
        ("m_yr",                        DataTypes.FLOAT),         # World space right direction
        ("m_zr",                        DataTypes.FLOAT),         # World space right direction
        ("m_xd",                        DataTypes.FLOAT),         # World space forward direction
        ("m_yd",                        DataTypes.FLOAT),         # World space forward direction
        ("m_zd",                        DataTypes.FLOAT),         # World space forward direction
        ("m_susp_pos",                  DataTypes.FLOAT * 4),     # Note: All wheel arrays have the order:
        ("m_susp_vel",                  DataTypes.FLOAT * 4),     # RL, RR, FL, FR
        ("m_wheel_speed",               DataTypes.FLOAT * 4),
        ("m_throttle",                  DataTypes.FLOAT),
        ("m_steer",                     DataTypes.FLOAT),
        ("m_brake",                     DataTypes.FLOAT),
        ("m_clutch",                    DataTypes.FLOAT),
        ("m_gear",                      DataTypes.FLOAT),
        ("m_gforce_lat",                DataTypes.FLOAT),
        ("m_gforce_lon",                DataTypes.FLOAT),
        ("m_lap",                       DataTypes.FLOAT),
        ("m_engineRate",                DataTypes.FLOAT),
        ("m_sli_pro_native_support",    DataTypes.FLOAT),     # SLI Pro support
        ("m_car_position",              DataTypes.FLOAT),     # car race position
        ("m_kers_level",                DataTypes.FLOAT),     # kers energy left
        ("m_kers_max_level",            DataTypes.FLOAT),     # kers maximum energy
        ("m_drs",                       DataTypes.FLOAT),     # 0 = off, 1 = on
        ("m_traction_control",          DataTypes.FLOAT),     # 0 (off) - 2 (high)
        ("m_anti_lock_brakes",          DataTypes.FLOAT),     # 0 (off) - 1 (on)
        ("m_fuel_in_tank",              DataTypes.FLOAT),     # current fuel mass
        ("m_fuel_capacity",             DataTypes.FLOAT),     # fuel capacity
        ("m_in_pits",                   DataTypes.FLOAT),     # 0 = none, 1 = pitting, 2 = in pit area
        ("m_sector",                    DataTypes.FLOAT),     # 0 = sector1, 1 = sector2, 2 = sector3
        ("m_sector1_time",              DataTypes.FLOAT),     # time of sector1 (or 0)
        ("m_sector2_time",              DataTypes.FLOAT),     # time of sector2 (or 0)
        ("m_brakes_temp",               DataTypes.FLOAT * 4), # brakes temperature (centigrade)
        ("m_tyres_pressure",            DataTypes.FLOAT * 4), # tyres pressure PSI
        ("m_team_info",                 DataTypes.FLOAT),     # team ID # ! not sure how this relates to enums
        ("m_total_laps",                DataTypes.FLOAT),     # total number of laps in this race
        ("m_track_size",                DataTypes.FLOAT),     # track size meters
        ("m_last_lap_time",             DataTypes.FLOAT),     # last lap time
        ("m_max_rpm",                   DataTypes.FLOAT),     # cars max RPM, at which point the rev limiter will kick in
        ("m_idle_rpm",                  DataTypes.FLOAT),     # cars idle RPM
        ("m_max_gears",                 DataTypes.FLOAT),     # maximum number of gears
        ("m_sessionType",               DataTypes.FLOAT),     # 0 = unknown, 1 = practice, 2 = qualifying, 3 = race
        ("m_drsAllowed",                DataTypes.FLOAT),     # 0 = not allowed, 1 = allowed, -1 = invalid / unknown
        ("m_track_number",              DataTypes.FLOAT),     # -1 for unknown, 0-21 for tracks
        ("m_vehicleFIAFlags",           DataTypes.FLOAT),     # -1 = invalid/unknown, 0 = none, 1 = green, 2 = blue, 3 = yellow, 4 = red
        ("m_era",                       DataTypes.FLOAT),     # era, 2017 (modern) or 1980 (classic)
        ("m_engine_temperature",        DataTypes.FLOAT),     # engine temperature (centigrade)
        ("m_gforce_vert",               DataTypes.FLOAT),     # vertical g-force component
        ("m_ang_vel_x",                 DataTypes.FLOAT),     # angular velocity x-component
        ("m_ang_vel_y",                 DataTypes.FLOAT),     # angular velocity y-component
        ("m_ang_vel_z",                 DataTypes.FLOAT),     # angular velocity z-component
        ("m_tyres_temperature",         DataTypes.BYTE * 4),  # tyres temperature (centigrade)
        ("m_tyres_wear",                DataTypes.BYTE * 4),  # tyre wear percentage
        ("m_tyre_compound",             DataTypes.BYTE),      # compound of tyre – 0 = ultra soft, 1 = super soft, 2 = soft, 3 = medium, 4 = hard, 5 = inter, 6 = wet
        ("m_front_brake_bias",          DataTypes.BYTE),      # front brake bias (percentage)
        ("m_fuel_mix",                  DataTypes.BYTE),      # fuel mix - 0 = lean, 1 = standard, 2 = rich, 3 = max
        ("m_currentLapInvalid",         DataTypes.BYTE),      # current lap invalid - 0 = valid, 1 = invalid
        ("m_tyres_damage",              DataTypes.BYTE * 4),  # tyre damage (percentage)
        ("m_front_left_wing_damage",    DataTypes.BYTE),      # front left wing damage (percentage)
        ("m_front_right_wing_damage",   DataTypes.BYTE),      # front right wing damage (percentage)
        ("m_rear_wing_damage",          DataTypes.BYTE),      # rear wing damage (percentage)
        ("m_engine_damage",             DataTypes.BYTE),      # engine damage (percentage)
        ("m_gear_box_damage",           DataTypes.BYTE),      # gear box damage (percentage)
        ("m_exhaust_damage",            DataTypes.BYTE),      # exhaust damage (percentage)
        ("m_pit_limiter_status",        DataTypes.BYTE),      # pit limiter status – 0 = off, 1 = on
        ("m_pit_speed_limit",           DataTypes.BYTE),      # pit speed limit in mph
        ("m_session_time_left",         DataTypes.FLOAT),     # time left in session in seconds 
        ("m_rev_lights_percent",        DataTypes.BYTE),      # rev lights indicator (percentage)
        ("m_is_spectating",             DataTypes.BYTE),      # whether the player is spectating
        ("m_spectator_car_index",       DataTypes.BYTE),      # index of the car being spectated
        # Car data
        ("m_num_cars",              DataTypes.BYTE),      # number of cars in data
        ("m_player_car_index",      DataTypes.BYTE),      # index of player's car in the array
        ("m_car_data",              CarUDPData * 20),           # data for all cars on track
        ("m_yaw",                   DataTypes.FLOAT),
        ("m_pitch",                 DataTypes.FLOAT),
        ("m_roll",                  DataTypes.FLOAT),
        ("m_x_local_velocity",      DataTypes.FLOAT),     # Velocity in local space
        ("m_y_local_velocity",      DataTypes.FLOAT),     # Velocity in local space
        ("m_z_local_velocity",      DataTypes.FLOAT),     # Velocity in local space
        ("m_susp_acceleration",     DataTypes.FLOAT * 4),     # RL, RR, FL, FR
        ("m_ang_acc_x",             DataTypes.FLOAT),     # angular acceleration x-component
        ("m_ang_acc_y",             DataTypes.FLOAT),     # angular acceleration x-component
        ("m_ang_acc_z",             DataTypes.FLOAT),     # angular acceleration x-component
    ]



### * MetaData

class MetaData:
    # standard network info
    port: int | None = 20777
    
    # use if a heartbeat is needed
    heartBeatPort: int | None = None
    heartBeatFunc: Callable | None = None
    
    # use for itinial hand shake
    handShakePort: int | None = None
    handShakeFunc: tuple[Callable, Callable] | None = None
    
    # use if the data needs decrypting
    decryptionFunc: Callable | None = None
    
    # use if there is a header packet
    headerInfo: type | None = None
    packetIDAttribute: str | None = None
    
    # use for shared memory
    allSharedMemoryNames: str | None | dict[str, str] = None
    
    # Common data attributes
    commonFieldMap = {
        "speed": "m_speed",
        "engineRPM": "m_engineRate",
        "gear": "m_gear",
        "throttle": "m_throttle",
        "brake": "m_brake",
        "clutch": "m_clutch",
        "steering": "m_steer",
    }
    
    # standard packet info
    packetInfo: dict[int, tuple[type, ...]] = {
        0: (UDPPacket,),
    }

