from __future__ import annotations
from collections.abc import Callable
from . import _dataTypes
from enum import Flag, IntEnum
from sys import version_info
import warnings


if version_info < (3, 11):
    from enum import Enum
    BaseStrEnum = (str, Enum)  # tuple of bases for older versions
    
    warnings.warn(
        f'''
        StrEnum requires Python 3.11 or higher
        (you're running {version_info.major}.{version_info.minor})
        Falling back to using base Enum
        ''',
        UserWarning,
        stacklevel=1
    )
else:
    from enum import StrEnum
    BaseStrEnum = (StrEnum,)  # tuple with StrEnum for Python 3.11+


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


### * Enums

class PACKET_ID(IntEnum):
    Motion = 0
    Session = 1
    LapData = 2
    Event = 3
    Participants = 4
    CarSetups = 5
    CarTelemetry = 6
    CarStatus = 7
    FinalClassification = 8
    LobbyInfo = 9
    CarDamage = 10
    SessionHistory = 11
    TyreSet = 12
    MotionEx = 13
    TimeTrial = 14
    LapPositions = 15
    CarTelemetry2 = 16

class TEAM_ID(IntEnum):
    Mercedes = 0
    Ferrari = 1
    Red_Bull_Racing = 2
    Williams = 3
    Aston_Martin = 4
    Alpine = 5
    RB = 6
    Haas = 7
    McLaren = 8
    Sauber = 9
    # McLaren_1988 = 10
    # McLaren_1991 = 11
    # Williams_1992 = 12
    # Ferrari_1995 = 13
    # Williams_1996 = 14
    # McLaren_1998 = 15
    # Ferrari_2002 = 16
    # Ferrari_2004 = 17
    # Renault_2006 = 18
    # Ferrari_2007 = 19
    # McLaren_2008 = 20
    # Redbull_2010 = 21
    # Ferrari_1976 = 22
    # ART_Grand_Prix = 23
    # Campos_Vexatec_Racing = 24
    # Carlin = 25
    # Charouz_Racing_System = 26
    # DAMS = 27
    # Russian_Time = 28
    # MP_Motorsport = 29
    # Pertamina = 30
    # McLaren_1990 = 31
    # Trident = 32
    # BWT_Arden = 33
    # McLaren_1976 = 34
    # Lotus_1972 = 35
    # Ferrari_1979 = 36
    # McLaren_1982 = 37
    # Williams_2003 = 38
    # Brawn_2009 = 39
    # Lotus_1978 = 40
    F1_Generic = 41
    # ART_GP_19 = 42
    # Campos_19 = 43
    # Carlin_19 = 44
    # Sauber_Junior_Charouz_19 = 45
    # Dams_19 = 46
    # Uni_Virtuosi_19 = 47
    # MP_Motorsport_19 = 48
    # Prema_19 = 49
    # Trident_19 = 50
    # Arden_19 = 51
    # Benetton_1994 = 53
    # Benetton_1995 = 54
    # Ferrari_2000 = 55
    # Jordan_1991 = 56
    # Ferrri_1990 = 63
    # McLaren_2010 = 64
    # Ferrari_2010 = 65
    # Art_GP_20 = 70
    # Campos_20 = 71
    # Carlin_20 = 72
    # Charouz_20 = 73
    # Dams_20 = 74
    # Uni_Virtuosi_20 = 75
    # MP_Motorsport_20 = 76
    # Prema_20 = 77
    # Trident_20 = 78
    # BWT_20 = 79
    # Hitech_20 = 80
    # Mercedes_2020 = 85
    # Ferrari_2020 = 86
    # Red_Bull_2020 = 87
    # Williams_2020 = 88
    # Racing_Point_2020 = 89
    # Renault_2020 = 90
    # Alpha_Tauri_2020 = 91
    # Haas_2020 = 92
    # McLaren_2020 = 93
    # Alfa_Romeo_2020 = 94
    # Aston_Martin_DB11_V12 = 95
    # Aston_Martin_Vantage_F1_Edition = 96
    # Aston_Martin_Vantage_Safety_Car = 97
    # Ferrari_F8_Tributo = 98
    # Ferrari_Roma = 99
    # McLaren_720S = 100
    # McLaren_Artura = 101
    # Mercedes_AMG_GT_Black_Series_Safety_Car = 102
    # Mercedes_AMG_GTR_Pro = 103
    F1_Custom_Team = 104
    # Prema_21 = 106
    # Uni_Virtuosi_21 = 107
    # Carlin_21 = 108
    # Hitech_21 = 109
    # Art_GP_21 = 110
    # MP_Motorsport_21 = 111
    # Charouz_21 = 112
    # Dams_21 = 113
    # Campos_21 = 114
    # BWT_21 = 115
    # Trident_21 = 116
    # Mercedes_AMG_GT_Black_Series = 117
    # Mercedes_22 = 118
    # Ferrari_22 = 119
    # Red_Bull_Racing_22 = 120
    # Williams_22 = 121
    # Aston_Martin_22 = 122
    # Alpine_22 = 123
    # Alpha_Tauri_22 = 124
    # Haas_22 = 125
    # McLaren_22 = 126
    # Alfa_Romeo_22 = 127
    # Konnersport_22 = 128
    Konnersport = 129
    # Prema_22 = 130
    # Uni_Virtuosi_22 = 131
    # Carlin_22 = 132
    # Hitech_22 = 133
    # Art_GP_22 = 134
    # MP_Motorsport_22 = 135
    # Charouz_22 = 136
    # Dams_22 = 137
    # Campos_22 = 138
    # BWT_22 = 139
    # Trident_22 = 140
    APXGP_24 = 142
    # Art_GP_23 = 143
    # Campos_23 = 144
    # Carlin_23 = 145
    # PHM_23 = 146
    # Dams_23 = 147
    # Hitech_23 = 148
    # MP_Motorsport_23 = 149
    # Prema_23 = 150
    # Trident_23 = 151
    # Van_Amersfoort_Racing_23 = 152
    # Virtuosi_23 = 153
    APXGP_25 = 154
    Konnersport_24 = 155
    Art_GP_24 = 158
    Campos_24 = 159
    Rodin_Motorsport_24 = 160
    AIX_Racing_24 = 161
    Dams_24 = 162
    Hitech_24 = 163
    MP_Motorsport_24 = 164
    Prema_24 = 165
    Trident_24 = 166
    Van_Amersfoort_Racing_24 = 167
    Invicta_24 = 168
    Mercedes_24 = 185
    Ferrari_24 = 186
    Red_Bull_Racing_24 = 187
    Williams_24 = 188
    Aston_Martin_24 = 189
    Alpine_24 = 190
    RB_24 = 191
    Haas_24 = 192
    McLaren_24 = 193
    Sauber_24 = 194
    # My_Team = 255
    UNKNOWN = 255
    Art_GP_25 = 465
    Campos_25 = 466
    Rodin_Motorsport_25 = 467
    AIX_Racing_25 = 468
    Dams_25 = 469
    Hitech_25 = 470
    MP_Motorsport_25 = 471
    Prema_25 = 472
    Trident_25 = 473
    Van_Amersfoort_Racing_25 = 474
    Invicta_25 = 475
    Mercedes_26 = 476
    Ferrari_26 = 477
    Red_Bull_Racing_26 = 478
    Williams_26 = 479
    Aston_Martin_26 = 480
    Alpine_26 = 481
    RB_26 = 482
    Haas_26 = 483
    McLaren_26 = 484
    Audi_26 = 485
    Cadilac_26 = 486

class DRIVER_ID(IntEnum):
    Carlos_Sainz = 0
    # Daniil_Kvyat = 1
    Daniel_Ricciardo = 2
    Fernando_Alonso = 3
    Felipe_Massa = 4
    # Kimi_Räikkönen = 6
    Lewis_Hamilton = 7
    # Marcus_Ericsson = 8
    Max_Verstappen = 9
    Nico_Hulkenberg = 10
    Kevin_Magnussen = 11
    # Romain_Grosjean = 12
    # Sebastian_Vettel = 13
    Sergio_Perez = 14
    Valtteri_Bottas = 15
    Esteban_Ocon = 17
    # Stoffel_Vandoorne = 18
    Lance_Stroll = 19
    Arron_Barnes = 20
    Martin_Giles = 21
    Alex_Murray = 22
    Lucas_Roth = 23
    Igor_Correia = 24
    Sophie_Levasseur = 25
    Jonas_Schiffer = 26
    Alain_Forest = 27
    Jay_Letourneau = 28
    Esto_Saari = 29
    Yasar_Atiyeh = 30
    Callisto_Calabresi = 31
    Naota_Izum = 32
    Howard_Clarke = 33
    Wilheim_KaufMann = 34
    Marie_Laursen = 35
    Flavio_Nieves = 36
    Peter_Belousov = 37
    Klimek_Michalski = 38
    Santiago_Moreno = 39
    Benjamin_Coppens = 40
    Noah_Visser = 41
    # Gert_Waldmuller = 42
    # Julian_Quesada = 43
    # Daniel_Jones = 44
    # Artem_Markelov = 45
    # Tadasuke_Makino = 46
    # Sean_Gelael = 47
    # Nyck_De_Vries = 48
    # Jack_Aitken = 49
    George_Russell = 50
    # Maximilian_Günther = 51
    # Nirei_Fukuzumi = 52
    # Luca_Ghiotto = 53
    Lando_Norris = 54
    # Sérgio_Sette_Câmara = 55
    # Louis_Delétraz = 56
    # Antonio_Fuoco = 57
    Charles_Leclerc = 58
    Pierre_Gasly = 59
    # Brendon_Hartley = 60
    # Sergey_Sirotkin = 61
    Alexander_Albon = 62
    # Nicholas_Latifi = 63
    # Dorlan_Boccolacci = 64
    # Niko_Kari = 65
    # Roberto_Merhi = 66
    # Arjun_Maini = 67
    # Alessio_Lorandi = 68
    # Ruben_Meijer = 69
    Rashid_Nair = 70
    Jack_Tremblay = 71
    # Devon_Butler = 72
    # Lukas_Weber = 73
    # Antonio_Giovinazzi = 74
    # Robert_Kubica = 75
    # Alain_Prost = 76
    Ayrton_Senna = 77
    # Nobuharu_Matsushita = 78
    # Nikita_Mazepin = 79
    Guanya_Zhou = 80
    # Mick_Schumacher = 81
    # Callum_Ilott = 82
    Juan_Manuel_Correa = 83
    # Jordan_King = 84
    # Mahaveer_Raghunathan = 85
    # Tatiana_Calderon = 86
    # Anthoine_Hubert = 87
    # Guiliano_Alesi = 88
    # Ralph_Boschung = 89
    Micheal_Schumacher = 90
    # Dan_Ticktum = 91
    # Marcus_Armstrong = 92
    # Christian_Lundgaard = 93
    Yuki_Tsunoda = 94
    # Jehan_Daruvala = 95
    # Gulherme_Samaia = 96
    # Pedro_Piquet = 97
    # Felipe_Drugovich = 98
    # Robert_Schwartzman = 99
    # Roy_Nissany = 100
    # Marino_Sato = 101
    Aidan_Jackson = 102
    # Casper_Akkerman = 103
    Jenson_Button = 109
    David_Coulthard = 110
    # Nico_Rosberg = 111
    Oscar_Piastri = 112
    Liam_Lawson = 113
    # Juri_Vips = 114
    # Theo_Pourchaire = 115
    Richard_Verschoor = 116
    # Lirim_Zendeli = 117
    # David_Beckmann = 118
    # Alessio_Deledda = 121
    # Bent_Viscaal = 122
    Enzo_Fittipaldi = 123
    Mark_Webber = 125
    Jacques_Villeneuve = 126
    Callie_Mayer = 127
    # Noah_Bell = 128
    # Jake_Hughes = 129
    # Frederik_Vesti = 130
    # Olli_Caldwell = 131
    Logan_Sargeant = 132
    # Cem_Bolukbasi = 133
    # Ayuma_Iwasa = 134
    # Clement_Novolak = 135
    Jack_Doohan = 136
    Amaury_Cordeel = 137
    Dennis_Hauger = 138
    # Calan_Williams = 139
    # Jamie_Chadwick = 140
    # Kamui_Kobayashi = 141
    # Pastor_Maldonado = 142
    # Mika_Hakkinen = 143
    # Nigel_Mansell = 144
    Zane_Maloney = 145
    Victor_Martins = 146
    Oliver_Bearman = 147
    Jak_Crawford = 148
    Isack_Hadjar = 149
    # Arthur_Leclerc = 150
    # Brad_Benavides = 151
    Roman_Stanek = 152
    Kush_Maini = 153
    # James_Hunt = 154
    # Juan_Pablo_Montoya = 155
    Brendon_Leigh = 156
    David_Tonizza = 157
    Jarno_Opmeer = 158
    Lucus_Blakeley = 159
    Paul_Aron = 160
    Gabriel_Bortoleto = 161
    Franco_Colapinto = 162
    Taylor_Barnard = 163
    Joshua_Dürksen = 164
    Andrea_Kimi_Antonelli = 165
    Ritomo_Miyata = 166
    Rafael_Villagómez = 167
    Zak_OSullivan = 168
    Pepe_Marti = 169
    Sonny_Hayes = 170
    Joshua_Pearce = 171
    Callum_Voisin = 172
    Matias_Zagazeta = 173
    Nikola_Tsolov = 174
    Tim_Tramnitz = 175
    Luca_Cortez = 185
    Luke_Browning = 186
    Cian_Shields = 187
    Arvid_Lindblad = 188
    Dino_Beganovic = 189
    Leonardo_Fornaroli = 190
    Oliver_Goethe = 191
    Gabriele_Minì = 192
    Sebastián_Montoya = 193
    Alexander_Dunne = 194
    Max_Esterson = 195
    Sami_Meguetounif = 196
    John_Bennet = 197
    UNKNOWN = 255

class TRACK_ID(IntEnum):
    Unknown = -1
    Melbourne = 0
    # Paul_Ricard = 1
    Shanghai = 2
    Sakhir_Bahrain = 3
    Catalunya = 4
    Monaco = 5
    Montreal = 6
    Silverstone = 7
    # Hockenheim = 8
    Hungaroring = 9
    Spa = 10
    Monza = 11
    Singapore = 12
    Suzuka = 13
    Abu_Dhabi = 14
    Texas = 15
    Brazil = 16
    Austria = 17
    # Sochi = 18
    Mexico = 19
    Baka_Azerbaijan = 20
    # Sakhir_Short = 21
    # Silverstone_Short = 22
    # Texas_Short = 23
    # Suzuka_Short = 24
    # Hanoi = 25
    Zandvoort = 26
    Imola = 27
    # Portimão = 28
    Jeddah = 29
    Miami = 30
    Las_Vegas = 31
    Losail = 32
    Silverstone_Reverse = 39
    Austrai_Reverse = 40
    Zandvoort_Reverse = 41
    Madrid = 42

class NATIONALITY_ID(IntEnum):
    American = 1
    Argentinean = 2
    Australian = 3
    Austrian = 4
    Azerbaijani = 5
    Bahraini = 6
    Belgian = 7
    Bolivian = 8
    Brazilian = 9
    British = 10
    Bulgarian = 11
    Cameroonian = 12
    Canadian = 13
    Chilaen = 14
    Chinese = 15
    Colombian = 16
    Costa_Rican = 17
    Croatian = 18
    Cypriot = 19
    Czech = 20
    Danish = 21
    Dutch = 22
    Ecuadorian = 23
    English = 24
    Emirian = 25
    Estonia = 26
    Finnish = 27
    French = 28
    German = 29
    Ghanaian = 30
    Greek = 31
    Guatemalan = 32
    Honduran = 33
    Hong_Konger = 34
    Hungarian = 35
    Icelander = 36
    Indian = 37
    Indonesian = 38
    Irish = 39
    Israeli = 40
    Italian = 41
    Jamaican = 42
    Japanese = 43
    Jordanian = 44
    Kuwaiti = 45
    Latvian = 46
    Lebanese = 47
    Lithuanian = 48
    Luxembourger = 49
    Malaysian = 50
    Maltese = 51
    Mexian = 52
    Monegasque = 53
    New_Zealander = 54
    Nicaraguan = 55
    Northen_Irish = 56
    Norwegian = 57
    Omani = 58
    Pakistani = 59
    Panamanian = 60
    Paraguayan = 61
    Peruvian = 62
    Polish = 63
    Portuguese = 64
    Qatari = 65
    Romanian = 66
    Russian = 67
    Salvadoran = 68
    Saudi = 69
    Scottish = 70
    Serbian = 71
    Singaporean = 72
    Slovakian = 73
    Slovenian = 74
    South_Korean = 75
    South_African = 76
    Spanish = 77
    Swedish = 78
    Swiss = 79
    Thai = 80
    Turkish = 81
    Uruguayan = 82
    Ukrainian = 83
    Venezuelan = 84
    Barbadian = 85
    Welsh = 86
    Vietnamese = 87
    Algerian = 88
    Bosnian = 89
    Filipino = 90
    UNKNOWN = 255

class EVENT_STRING_CODE(*BaseStrEnum):
    Session_Started = "SSTA"
    Session_Ended = "SEND"
    Fastest_Lap = "FTLP"
    Retirement = "RTMT"
    DRS_Enabled = "DRSE"
    DRS_Disabled = "DRSD"
    Team_Mate_In_Pits = "TMPT"
    Chequered_Flag = "CHQF"
    Race_Winner = "RCWN"
    Penalty_Issued = "PENA"
    Speed_Trap_Triggered = "SPTP"
    Start_Lights = "STLG"
    Lights_Out = "LGOT"
    Drive_Through_Served = "DTSV"
    Stop_Go_Served = "SGSV"
    Flashback = "FLBK"
    Button_status = "BUTN"
    Red_Flag = "RDFL"
    Overtake = "OVTK"
    Safety_Car = "SCAR"
    Collision = "COLL"

class SURFACE_TYPE(IntEnum):
    Tarmac = 0
    Rumble_Strip = 1
    Concrete = 2
    Rock = 3
    Gravel = 4
    Mud = 5
    Sand = 6
    Grass = 7
    Water = 8
    Cobblestone = 9
    Metal = 10
    Ridged = 11

class PENALTY_TYPE(IntEnum):
    Drive_Through = 0
    Stop_Go = 1
    Grid_Penalty = 2
    Penalty_Reminder = 3
    Time_Penalty = 4
    Warning = 5
    Disqualied = 6
    Removed_From_Formation_Lap = 7
    Parked_Too_Long_Timer = 8
    Tyre_Regulations = 9
    This_Lap_Invalidated = 10
    This_And_Next_Lap_Invalidated = 11
    This_Lap_Invalidated_Without_Reason = 12
    This_And_Next_Lap_Invalidated_Without_Reason = 13
    This_And_Previous_Lap_Invalidated = 14
    This_And_Previous_Lap_Invalidated_Without_Reason = 15
    Retired = 16
    Black_Flag_Timer = 17

class INFRINGEMENT_TYPE(IntEnum):
    Blocking_By_Slow_Driving = 0
    Blocking_By_Wrong_Way_Driving = 1
    Reversing_Off_The_Start_Line = 2
    Big_Collision = 3
    Small_Collision = 4
    Collision_Failed_To_Hand_Back_Position_Single = 5
    Collision_Failed_To_Hand_Back_Position_Multiple = 6
    Corner_Cutting_Gained_Time = 7
    Corner_Cutting_Overtake_Single = 8
    Corner_Cutting_Overtake_Multiple = 9
    Crossed_Pit_Exit_Lane = 10
    Ignoring_Blue_Flags = 11
    Ignoring_Yellow_Flags = 12
    Ignoring_Drive_Through = 13
    Too_Many_Drive_Throughs = 14
    Drive_Through_Reminder_Serve_Within_N_Laps = 15
    Drive_Through_Reminder_Serve_This_Lap = 16
    Pit_Lane_Speeding = 17
    Parked_For_Too_Long = 18
    Ignoring_Tyre_Regulations = 19
    Too_Many_Penalties = 20
    Multiple_Warnings = 21
    Approaching_Disqualification = 22
    Tyre_Regulations_Select_Single = 23
    Tyre_Regulations_Select_Multiple = 24
    Lap_Invalidated_Corner_Cutting = 25
    Lap_Invalidated_Running_Wide = 26
    Corner_Cutting_Ran_Wide_Gained_Time_Minor = 27
    Corner_Cutting_Ran_Wide_Gained_Time_Significant = 28
    Corner_Cutting_Ran_Wide_Gained_Time_Extreme = 29
    Lap_Invalidated_Wall_Riding = 30
    Lap_Invalidated_Flashback_Used = 31
    Lap_Invalidated_Reset_To_Track = 32
    Blocking_The_Pitlane = 33
    Jump_Start = 34
    Safety_Car_To_Car_Collision = 35
    Safety_Car_Illegal_Overtake = 36
    Safety_Car_Exceeding_Allowed_Pace = 37
    Virtual_Safety_Car_Exceeding_Allowed_Pace = 38
    Formation_Lap_Below_Allowed_Speed = 39
    Formation_Lap_Parking = 40
    Retired_Mechanical_Failure = 41
    Retired_Terminally_Damaged = 42
    Safety_Car_Falling_Too_Far_Back = 43
    Black_Flag_Timer = 44
    Unserved_Stop_Go_Penalty = 45
    Unserved_Drive_Through_Penalty = 46
    Engine_Component_Change = 47
    Gearbox_Change = 48
    Parc_Ferme_Change = 49
    League_Grid_Penalty = 50
    Retry_Penalty = 51
    Illegal_Time_Gain = 52
    Mandatory_Pitstop = 53
    Attribute_Assigned = 54

class GAME_MODE(IntEnum):
    # Event_Mode = 0
    # Grand_Prix = 3
    Grand_Prix_23 = 4
    Time_Trial = 5
    Splitscreen = 6
    Online_Custom = 7
    # Online_League = 8
    # Career_Invitational = 11
    # Championship_Invitational = 12
    # Championship = 13
    # Online_Championship = 14
    Online_Weekly_Event = 15
    Story_Mode_Breaking_Point = 17
    # Career_22 = 19
    # Career_22_Online = 20
    # Career_23 = 21
    # Career_23_Online = 22
    # Driver_Career_24 = 23
    # Career_24_Online = 24
    # My_Team_Career_24 = 25
    # Curated_Career_24 = 26
    My_Team_Career_25 = 27
    Driver_Career_25 = 28
    Career_25_Online = 29
    Challenge_Career_25 = 30
    Story_Mode_APXGP = 75
    Benchmark = 127

class RULESET(IntEnum):
    Practice_and_Qualifying = 0
    Race = 1
    Time_Trial = 2
    # Time_Attack = 4
    # Checkpoint_Challenge = 6
    # Autocross = 8
    # Drift = 9
    # Avererage_Speed_Zone = 10
    # Rival_Duel = 11
    Elimination = 12

class SESSION_TYPE(IntEnum):
    Unknown = 0
    Practice_1 = 1
    Practice_2 = 2
    Practice_3 = 3
    Short_Practise = 4
    Qualifying_1 = 5
    Qualifying_2 = 6
    Qualifying_3 = 7
    Short_Qualifying = 8
    One_Shot_Qualifying = 9
    Sprint_Shootout_1 = 10
    Sprint_Shootout_2 = 11
    Sprint_Shootout_3 = 12
    Short_Sprint_Shootout = 13
    One_Short_Sprint_Shootout = 14
    Race = 15
    Race_2 = 16
    Race_3 = 17
    Time_Trial = 18

class BUTTON_FLAGS(Flag):
    Cross_or_A = 1
    Triangle_or_Y = 2
    Circle_or_B = 4
    Square_or_X = 8
    DPad_Left = 16
    DPad_Right = 32
    DPad_Up = 64
    DPad_Down = 128
    Options_or_Menu = 256
    L1_LB = 512
    R1_RB = 1024
    L2_LT = 2048
    R2_RT = 4096
    Left_Stick_Click = 8192
    Right_Stick_Click = 16384
    Special = 32768
    UDP_Action_1 = 65536
    UDP_Action_2 = 131072
    UDP_Action_3 = 262144
    UDP_Action_4 = 524288
    UDP_Action_5 = 1048576
    UDP_Action_6 = 2097152
    UDP_Action_7 = 4194304
    UDP_Action_8 = 8388608
    UDP_Action_9 = 16777216
    UDP_Action_10 = 33554432
    UDP_Action_11 = 67108864
    UDP_Action_12 = 134217728


### * Data Structure

### Packet Header -- 32 bytes

class PacketHeader(DataTypes.STRUCTURE):
    _pack_ = 1 # !!REQUIRED - is required or error occurs - Buffer size too small
    _enums_: dict[type, tuple[str, ...]] = {
        PACKET_ID: ("m_packetId",),
    }
    _fields_ = [
        ("m_packetFormat",              DataTypes.UNSIGNED_INT16),    # 2026
        ("m_gameYear",                  DataTypes.UNSIGNED_INT8),     # Game year - last two digits e.g. 25
        ("m_gameMajorVersion",          DataTypes.UNSIGNED_INT8),     # Game major version - "X.00"
        ("m_gameMinorVersion",          DataTypes.UNSIGNED_INT8),     # Game minor version - "1.XX"
        ("m_packetVersion",             DataTypes.UNSIGNED_INT8),     # Version of this packet type, all start from 1
        ("m_packetId",                  DataTypes.UNSIGNED_INT8),     # Identifier for the packet type, see below
        ("m_sessionUID",                DataTypes.UNSIGNED_INT64),    # Unique identifier for the session
        ("m_sessionTime",               DataTypes.FLOAT),             # Session timestamp
        ("m_frameIdentifier",           DataTypes.UNSIGNED_INT32),    # Identifier for the frame the data was retrieved on
        ("m_overallFrameIdentifier",    DataTypes.UNSIGNED_INT32),    # Overall identifier for the frame the data was retrieved on, doesn't go back after flashbacks
        ("m_playerCarIndex",            DataTypes.UNSIGNED_INT8),     # Index of player's car in the array
        ("m_secondaryPlayerCarIndex",   DataTypes.UNSIGNED_INT8),     # Index of secondary player's car in the array (splitscreen), 255 if no second player
    ]


### Motion Packet -- Rate as specified in menus -- 1325 bytes

class CarMotionData(DataTypes.STRUCTURE):
    # _pack_ = 1 # !!REQUIRED - is required or error occurs - Buffer size too small
    _fields_ = [
        ("m_worldPositionX",        DataTypes.FLOAT),         # World space X position - metres
        ("m_worldPositionY",        DataTypes.FLOAT),         # World space Y position
        ("m_worldPositionZ",        DataTypes.FLOAT),         # World space Z position
        ("m_worldVelocityX",        DataTypes.FLOAT),         # Velocity in world space X – metres/s
        ("m_worldVelocityY",        DataTypes.FLOAT),         # Velocity in world space Y
        ("m_worldVelocityZ",        DataTypes.FLOAT),         # Velocity in world space Z
        ("m_worldForwardDirX",      DataTypes.SIGNED_INT16),  # World space forward X direction (normalised)
        ("m_worldForwardDirY",      DataTypes.SIGNED_INT16),  # World space forward Y direction (normalised)
        ("m_worldForwardDirZ",      DataTypes.SIGNED_INT16),  # World space forward Z direction (normalised)
        ("m_worldRightDirX",        DataTypes.SIGNED_INT16),  # World space right X direction (normalised)
        ("m_worldRightDirY",        DataTypes.SIGNED_INT16),  # World space right Y direction (normalised)
        ("m_worldRightDirZ",        DataTypes.SIGNED_INT16),  # World space right Z direction (normalised)
        ("m_gForceLateral",         DataTypes.FLOAT),         # Lateral G-Force component
        ("m_gForceLongitudinal",    DataTypes.FLOAT),         # Longitudinal G-Force component
        ("m_gForceVertical",        DataTypes.FLOAT),         # Vertical G-Force component
        ("m_yaw",                   DataTypes.FLOAT),         # Yaw angle in radians
        ("m_pitch",                 DataTypes.FLOAT),         # Pitch angle in radians
        ("m_roll",                  DataTypes.FLOAT),         # Roll angle in radians
    ]

class PacketMotionData(DataTypes.STRUCTURE):
    _pack_ = 1 # !!REQUIRED - is required or error occurs - Buffer size too small
    _fields_ = [
        ("m_header",        PacketHeader),          # Header
        ("m_carMotionData", CarMotionData * 24),    # Data for all cars on track
    ]


### Session Packet -- 2 per second -- 926 bytes

class MarshalZone(DataTypes.STRUCTURE):
    _pack_ = 1 # !!REQUIRED - is required or error occurs
    _fields_ = [
        ("m_zoneStart", DataTypes.FLOAT),         # Fraction (0..1) of way through the lap the marshal zone starts
        ("m_zoneFlag",  DataTypes.SIGNED_INT8),   # -1 = invalid/unknown, 0 = none, 1 = green, 2 = blue, 3 = yellow
    ]

class ActiveAeroZone(DataTypes.STRUCTURE):
    _pack_ = 1 # !!REQUIRED - is required or error occurs
    _fields_ = [
        ("m_zoneStart", DataTypes.FLOAT), # Fraction (0..1) of way through the lap the Active Aero zone starts
        ("m_zoneEnd",   DataTypes.FLOAT), # Fraction (0..1) of way through the lap the Active Aero zone ends
    ]

class DRSZone(DataTypes.STRUCTURE):
    _pack_ = 1 # !!REQUIRED - is required or error occurs
    _fields_ = [
        ("m_zoneStart", DataTypes.FLOAT), # Fraction (0..1) of way through the lap the DRS zone starts
        ("m_zoneEnd",   DataTypes.FLOAT), # Fraction (0..1) of way through the lap the DRS zone ends
    ]

class WeatherForecastSample(DataTypes.STRUCTURE):
    _pack_ = 1 # !!REQUIRED - is required or error occurs
    _enums_: dict[type, tuple[str, ...]] = {
        SESSION_TYPE: ("m_sessionType",),
    }
    _fields_ = [
        ("m_sessionType",               DataTypes.UNSIGNED_INT8), # 0 = unknown, see appendix
        ("m_timeOffset",                DataTypes.UNSIGNED_INT8), # Time in minutes the forecast is for
        ("m_weather",                   DataTypes.UNSIGNED_INT8), # Weather - 0 = clear, 1 = light cloud, 2 = overcast, 3 = light rain, 4 = heavy rain, 5 = storm
        ("m_trackTemperature",          DataTypes.SIGNED_INT8),   # Track temp. in degrees Celsius
        ("m_trackTemperatureChange",    DataTypes.SIGNED_INT8),   # Track temp. change – 0 = up, 1 = down, 2 = no change
        ("m_airTemperature",            DataTypes.SIGNED_INT8),   # Air temp. in degrees celsius
        ("m_airTemperatureChange",      DataTypes.SIGNED_INT8),   # Air temp. change – 0 = up, 1 = down, 2 = no change
        ("m_rainPercentage",            DataTypes.UNSIGNED_INT8), # Rain percentage (0-100)
    ]

class PacketSessionData(DataTypes.STRUCTURE):
    _pack_ = 1 # !!REQUIRED - is required or error occurs
    _enums_: dict[type, tuple[str, ...]] = {
        SESSION_TYPE: ("m_sessionType",),
        TRACK_ID: ("m_trackId",),
        GAME_MODE: ("m_gameMode",),
        RULESET: ("m_ruleSet",),
    }
    _array_counts_ = {
        "m_marshalZones": "m_numMarshalZones",
        "m_weatherForecastSamples": "m_numWeatherForecastSamples",
        "m_weekendStructure": "m_numSessionsInWeekend",
        "m_activeAeroZonesFull": "m_numActiveAeroZonesFull",
        "m_activeAeroZonesPartial": "m_numActiveAeroZonesPartial",
        "m_drsZones": "m_numDRSZones",
    }
    _fields_ = [
        ("m_header",                            PacketHeader),                          # Header
        ("m_weather",                           DataTypes.UNSIGNED_INT8),         # Weather - 0 = clear, 1 = light cloud, 2 = overcast, 3 = light rain, 4 = heavy rain, 5 = storm
        ("m_trackTemperature",                  DataTypes.SIGNED_INT8),           # Track temp. in degrees celsius
        ("m_airTemperature",                    DataTypes.SIGNED_INT8),           # Air temp. in degrees celsius
        ("m_totalLaps",                         DataTypes.UNSIGNED_INT8),         # Total number of laps in this race
        ("m_trackLength",                       DataTypes.UNSIGNED_INT16),        # Track length in metres
        ("m_sessionType",                       DataTypes.UNSIGNED_INT8),         # 0 = unknown, see appendix
        ("m_trackId",                           DataTypes.SIGNED_INT8),           # -1 for unknown, see appendix
        ("m_formula",                           DataTypes.UNSIGNED_INT8),         # Formula, 0 = F1 Modern, 1 = F1 Classic, 2 = F2, 3 = F1 Generic, 4 = Beta, 6 = Esports, 8 = F1 World, 9 = F1 Elimination
        ("m_sessionTimeLeft",                   DataTypes.UNSIGNED_INT16),        # Time left in session in seconds
        ("m_sessionDuration",                   DataTypes.UNSIGNED_INT16),        # Session duration in seconds
        ("m_pitSpeedLimit",                     DataTypes.UNSIGNED_INT8),         # Pit speed limit in kilometres per hour
        ("m_gamePaused",                        DataTypes.UNSIGNED_INT8),         # Whether the game is paused
        ("m_isSpectating",                      DataTypes.UNSIGNED_INT8),         # Whether the player is spectating
        ("m_spectatorCarIndex",                 DataTypes.UNSIGNED_INT8),         # Index of the car being spectated
        ("m_sliProNativeSupport",               DataTypes.UNSIGNED_INT8),         # SLI Pro support, 0 = inactive, 1 = active
        ("m_numMarshalZones",                   DataTypes.UNSIGNED_INT8),         # Number of marshal zones to follow
        ("m_marshalZones",                      MarshalZone * 21),                      # List of marshal zones – max 21
        ("m_safetyCarStatus",                   DataTypes.UNSIGNED_INT8),         # 0 = no safety car, 1 = full, 2 = virtual, 3 = formation lap
        ("m_networkGame",                       DataTypes.UNSIGNED_INT8),         # 0 = offline, 1 = online
        ("m_numWeatherForecastSamples",         DataTypes.UNSIGNED_INT8),         # Number of weather samples to follow
        ("m_weatherForecastSamples",            WeatherForecastSample * 64),            # Array of weather forecast samples
        ("m_forecastAccuracy",                  DataTypes.UNSIGNED_INT8),         # 0 = Perfect, 1 = Approximate
        ("m_aiDifficulty",                      DataTypes.UNSIGNED_INT8),         # AI Difficulty rating – 0-110
        ("m_seasonLinkIdentifier",              DataTypes.UNSIGNED_INT32),        # Identifier for season - persists across saves
        ("m_weekendLinkIdentifier",             DataTypes.UNSIGNED_INT32),        # Identifier for weekend - persists across saves
        ("m_sessionLinkIdentifier",             DataTypes.UNSIGNED_INT32),        # Identifier for session - persists across saves
        ("m_pitStopWindowIdealLap",             DataTypes.UNSIGNED_INT8),         # Ideal lap to pit on for current strategy (player)
        ("m_pitStopWindowLatestLap",            DataTypes.UNSIGNED_INT8),         # Latest lap to pit on for current strategy (player)
        ("m_pitStopRejoinPosition",             DataTypes.UNSIGNED_INT8),         # Predicted position to rejoin at (player)
        ("m_steeringAssist",                    DataTypes.UNSIGNED_INT8),         # 0 = off, 1 = on
        ("m_brakingAssist",                     DataTypes.UNSIGNED_INT8),         # 0 = off, 1 = low, 2 = medium, 3 = high
        ("m_gearboxAssist",                     DataTypes.UNSIGNED_INT8),         # 1 = manual, 2 = manual & suggested gear, 3 = auto
        ("m_pitAssist",                         DataTypes.UNSIGNED_INT8),         # 0 = off, 1 = on
        ("m_pitReleaseAssist",                  DataTypes.UNSIGNED_INT8),         # 0 = off, 1 = on
        ("m_ERSAssist",                         DataTypes.UNSIGNED_INT8),         # 0 = off, 1 = on
        ("m_DRSAssist",                         DataTypes.UNSIGNED_INT8),         # 0 = off, 1 = on
        ("m_dynamicRacingLine",                 DataTypes.UNSIGNED_INT8),         # 0 = off, 1 = corners only, 2 = full
        ("m_dynamicRacingLineType",             DataTypes.UNSIGNED_INT8),         # 0 = 2D, 1 = 3D
        ("m_gameMode",                          DataTypes.UNSIGNED_INT8),         # Game mode id - see appendix
        ("m_ruleSet",                           DataTypes.UNSIGNED_INT8),         # Ruleset - see appendix
        ("m_timeOfDay",                         DataTypes.UNSIGNED_INT32),        # Local time of day - minutes since midnight
        ("m_sessionLength",                     DataTypes.UNSIGNED_INT8),         # 0 = None, 2 = Very Short, 3 = Short, 4 = Medium, 5 = Medium Long, 6 = Long, 7 = Full
        
        ("m_speedUnitsLeadPlayer",              DataTypes.UNSIGNED_INT8),         # 0 = MPH, 1 = KPH
        ("m_temperatureUnitsLeadPlayer",        DataTypes.UNSIGNED_INT8),         # 0 = Celsius, 1 = Fahrenheit
        ("m_speedUnitsSecondaryPlayer",         DataTypes.UNSIGNED_INT8),         # 0 = MPH, 1 = KPH
        ("m_temperatureUnitsSecondaryPlayer",   DataTypes.UNSIGNED_INT8),         # 0 = Celsius, 1 = Fahrenheit
        ("m_numSafetyCarPeriods",               DataTypes.UNSIGNED_INT8),         # Number of safety cars called during session
        ("m_numVirtualSafetyCarPeriods",        DataTypes.UNSIGNED_INT8),         # Number of virtual safety cars called
        ("m_numRedFlagPeriods",                 DataTypes.UNSIGNED_INT8),         # Number of red flags called during session
        ("m_equalCarPerformance",               DataTypes.UNSIGNED_INT8),         # 0 = Off, 1 = On
        ("m_recoveryMode",                      DataTypes.UNSIGNED_INT8),         # 0 = None, 1 = Flashbacks, 2 = Auto-recovery
        ("m_flashbackLimit",                    DataTypes.UNSIGNED_INT8),         # 0 = Low, 1 = Medium, 2 = High, 3 = Unlimited
        ("m_surfaceType",                       DataTypes.UNSIGNED_INT8),         # 0 = Simplified, 1 = Realistic
        ("m_lowFuelMode",                       DataTypes.UNSIGNED_INT8),         # 0 = Easy, 1 = Hard
        ("m_raceStarts",                        DataTypes.UNSIGNED_INT8),         # 0 = Manual, 1 = Assisted
        ("m_tyreTemperature",                   DataTypes.UNSIGNED_INT8),         # 0 = Surface only, 1 = Surface & Carcass
        ("m_pitLaneTyreSim",                    DataTypes.UNSIGNED_INT8),         # 0 = On, 1 = Off
        ("m_carDamage",                         DataTypes.UNSIGNED_INT8),         # 0 = Off, 1 = Reduced, 2 = Standard, 3 = Simulation
        ("m_carDamageRate",                     DataTypes.UNSIGNED_INT8),         # 0 = Reduced, 1 = Standard, 2 = Simulation
        ("m_collisions",                        DataTypes.UNSIGNED_INT8),         # 0 = Off, 1 = Player-to-Player Off, 2 = On
        ("m_collisionsOffForFirstLapOnly",      DataTypes.UNSIGNED_INT8),         # 0 = Disabled, 1 = Enabled
        ("m_mpUnsafePitRelease",                DataTypes.UNSIGNED_INT8),         # 0 = On, 1 = Off (Multiplayer)
        ("m_mpOffForGriefing",                  DataTypes.UNSIGNED_INT8),         # 0 = Disabled, 1 = Enabled (Multiplayer)
        ("m_cornerCuttingStringency",           DataTypes.UNSIGNED_INT8),         # 0 = Regular, 1 = Strict
        ("m_parcFermeRules",                    DataTypes.UNSIGNED_INT8),         # 0 = Off, 1 = On
        ("m_pitStopExperience",                 DataTypes.UNSIGNED_INT8),         # 0 = Automatic, 1 = Broadcast, 2 = Immersive
        ("m_safetyCar",                         DataTypes.UNSIGNED_INT8),         # 0 = Off, 1 = Reduced, 2 = Standard, 3 = Increased
        ("m_safetyCarExperience",               DataTypes.UNSIGNED_INT8),         # 0 = Broadcast, 1 = Immersive
        ("m_formationLap",                      DataTypes.UNSIGNED_INT8),         # 0 = Off, 1 = On
        ("m_formationLapExperience",            DataTypes.UNSIGNED_INT8),         # 0 = Broadcast, 1 = Immersive
        ("m_redFlags",                          DataTypes.UNSIGNED_INT8),         # 0 = Off, 1 = Reduced, 2 = Standard, 3 = Increased
        ("m_affectsLicenceLevelSolo",           DataTypes.UNSIGNED_INT8),         # 0 = Off, 1 = On
        ("m_affectsLicenceLevelMP",             DataTypes.UNSIGNED_INT8),         # 0 = Off, 1 = On
        ("m_numSessionsInWeekend",              DataTypes.UNSIGNED_INT8),         # Number of session in following array
        ("m_weekendStructure",                  DataTypes.UNSIGNED_INT8 * 12),    # List of session types to show weekend structure

        ("m_sector2LapDistanceStart",           DataTypes.FLOAT),                 # Distance in m around track where sector 2 starts
        ("m_sector3LapDistanceStart",           DataTypes.FLOAT),                 # Distance in m around track where sector 3 starts
        
        # Aero and DRS zones
        ("m_activeAeroTrackStatus",         DataTypes.UNSIGNED_INT8),       # 0 = Full, 1 = Partial
        ("m_numActiveAeroZonesFull",        DataTypes.UNSIGNED_INT8),       # Number of Active Aero zones to follow
        ("m_activeAeroZonesFull",           ActiveAeroZone * 8),            # List of Active Aero zones -max 8
        ("m_numActiveAeroZonesPartial",     DataTypes.UNSIGNED_INT8),       # Number of Active Aero zones to follow
        ("m_activeAeroZonesPartial",        ActiveAeroZone * 8),            # List of Active Aero zones -max 8
        ("m_numDRSZones",                   DataTypes.UNSIGNED_INT8),       # Number of DRS zones to follow
        ("m_drsZones",                      DRSZone * 4),                   # List of DRS zones -max 4
        ("m_startReactionTime",             DataTypes.FLOAT),               # Driver start reaction time in seconds 0.0f if assisted starts
        ("m_antiLockBrakesAssist",          DataTypes.UNSIGNED_INT8),       # 0 = Off, 1 = On
        ("m_tractionControlAssist",         DataTypes.UNSIGNED_INT8),       # 0 = Off, 1 = Medium, 2 = Full
        ("m_dynamicRacingLineHiVis",        DataTypes.UNSIGNED_INT8),       # 0 = Off, 1 = On
        ("m_dynamicRacingLineColourBlind",  DataTypes.UNSIGNED_INT8),       # 0 = Off, 1 = Protanopia, 2 = Deuteranopia, 3 = Tritanopia
        ("m_recurringRewindPrompt",         DataTypes.UNSIGNED_INT8),       # 0 = Off, 1 = On
    ]


### Lap Data Packet -- Rate as specified in menus -- 1399 bytes

class LapData(DataTypes.STRUCTURE):
    _pack_ = 1 # !!REQUIRED - is required or error occurs - Buffer size too small (101 instead of at least 113 bytes)
    _fields_ = [
        ("m_lastLapTimeInMs",               DataTypes.UNSIGNED_INT32),    # Last lap time in milliseconds
        ("m_currentLapTimeInMs",            DataTypes.UNSIGNED_INT32),    # Current time around the lap in milliseconds
        ("m_sector1TimeInMs",               DataTypes.UNSIGNED_INT16),    # Sector 1 time in milliseconds
        ("m_sector1TimeInMinutes",          DataTypes.UNSIGNED_INT8),     # Sector 1 whole minute part
        ("m_sector2TimeInMs",               DataTypes.UNSIGNED_INT16),    # Sector 2 time in milliseconds
        ("m_sector2TimeInMinutes",          DataTypes.UNSIGNED_INT8),     # Sector 2 whole minute part
        ("m_deltaToCarInFrontMSPart",       DataTypes.UNSIGNED_INT16),    # Time delta to car in front milliseconds part
        ("m_deltaToCarInFrontMinutesPart",  DataTypes.UNSIGNED_INT8),     # Time delta to car in front whole minute part
        ("m_deltaToRaceLeaderMSPart",       DataTypes.UNSIGNED_INT16),    # Time delta to race leader milliseconds part
        ("m_deltaToRaceLeaderMinutesPart",  DataTypes.UNSIGNED_INT8),     # Time delta to race leader whole minute part
        ("m_lapDistance",                   DataTypes.FLOAT),             # Distance vehicle is around current lap in metres - can, be negative if line not crossed yet
        ("m_totalDistance",                 DataTypes.FLOAT),             # Total distance travelled in session in metres - can, be negative if line not crossed yet
        ("m_safetyCarDelta",                DataTypes.FLOAT),             # Delta in seconds for safety car
        ("m_car_position",                  DataTypes.UNSIGNED_INT8),     # Car race position
        ("m_currentLapNum",                 DataTypes.UNSIGNED_INT8),     # Current lap number
        ("m_pitStatus",                     DataTypes.UNSIGNED_INT8),     # 0 = none, 1 = pitting, 2 = in pit area
        ("m_numPitStops",                   DataTypes.UNSIGNED_INT8),     # Number of pit stops taken in this race
        ("m_sector",                        DataTypes.UNSIGNED_INT8),     # 0 = sector1, 1 = sector2, 2 = sector3
        ("m_currentLapInvalid",             DataTypes.UNSIGNED_INT8),     # Current lap invalid - 0 = valid, 1 = invalid
        ("m_penalties",                     DataTypes.UNSIGNED_INT8),     # Accumulated time penalties in seconds to be added
        ("m_totalWarnings",                 DataTypes.UNSIGNED_INT8),     # Accumulated number of warnings issued
        ("m_cornerCuttingWarnings",         DataTypes.UNSIGNED_INT8),     # Accumulated number of corners cutting warnings issued
        ("m_numUnservedDriveThroughPens",   DataTypes.UNSIGNED_INT8),     # Num drive through pens left to serve
        ("m_numUnservedStopGoPens",         DataTypes.UNSIGNED_INT8),     # Num stop go pens left to serve
        ("m_gridPosition",                  DataTypes.UNSIGNED_INT8),     # Grid position the vehicle started the race in
        ("m_driverStatus",                  DataTypes.UNSIGNED_INT8),     # Status of driver - 0 = in garage, 1 = flying lap, 2 = in lap, 3 = out lap, 4 = on track
        ("m_resultStatus",                  DataTypes.UNSIGNED_INT8),     # Result status - 0 = invalid, 1 = inactive, 2 = active, 3 = finished, 4 = didnotfinish, 5 = disqualified, 6 = not classified, 7 = retired
        ("m_pitLaneTimerActive",            DataTypes.UNSIGNED_INT8),     # Pit lane timing, 0 = inactive, 1 = active
        ("m_pitLaneTimeInLaneInMs",         DataTypes.UNSIGNED_INT16),    # If active, the current time spent in the pit lane in ms
        ("m_pitStopTimerInMs",              DataTypes.UNSIGNED_INT16),    # Time of the actual pit stop in ms
        ("m_pitStopShouldServePen",         DataTypes.UNSIGNED_INT8),     # Whether the car should serve a penalty at this stop
        ("m_speedTrapFastestSpeed",         DataTypes.FLOAT),             # Fastest speed through speed trap for this car in kmph
        ("m_speedTrapFastestLap",           DataTypes.UNSIGNED_INT8),     # Lap no the fastest speed was achieved, 255 = not set
    ]

class PacketLapData(DataTypes.STRUCTURE):
    _pack_ = 1 # !!REQUIRED - is required or error occurs - Buffer size too small (101 instead of at least 113 bytes)
    _fields_ = [
        ("m_header",                PacketHeader),                      # Header
        ("m_lapData",               LapData * 24),                      # Lap data for all cars on track
        ("m_timeTrialPBCarIdx",     DataTypes.UNSIGNED_INT8),     # Index of Personal Best car in time trial (255 if invalid)
        ("m_timeTrialRivalCarIdx",  DataTypes.UNSIGNED_INT8),     # Index of Rival car in time trial (255 if invalid)
    ]


### Event Packet -- When the event occurs -- 45 bytes

class FastestLap(DataTypes.STRUCTURE):
    _fields_ = [
        ("vehicleIdx",  DataTypes.UNSIGNED_INT8), # Vehicle index of car achieving fastest lap
        ("lapTime",     DataTypes.FLOAT),         # Lap time is in seconds
    ]

class Retirement(DataTypes.STRUCTURE):
    _fields_ = [
        ("vehicleIdx",  DataTypes.UNSIGNED_INT8),     # Vehicle index of car retiring
        ("reason",      DataTypes.UNSIGNED_INT8)      # Reason - 0 = invalid, 1 = retired, 2 = finished, 3 = terminal damage, 4 = inactive, 5 = not enough laps completed, 6 = black flagged, 7 = red flagged, 8 = mechanical failure, 9 = session skipped, 10 = session simulated
    ]

class DRSDisabled(DataTypes.STRUCTURE):
    _fields_ = [
        ("reason",  DataTypes.UNSIGNED_INT8)  # 0 = Wet track, 1 = Safety car deployed, 2 = Red flag, 3 = Min lap not reached
    ]

class TeamMateInPits(DataTypes.STRUCTURE):
    _fields_ = [
        ("vehicleIdx",  DataTypes.UNSIGNED_INT8)  # Vehicle index of team mate
    ]  

class RaceWinner(DataTypes.STRUCTURE):
    _fields_ = [
        ("vehicleIdx",  DataTypes.UNSIGNED_INT8)  # Vehicle index of the race winner
    ]  

class Penalty(DataTypes.STRUCTURE):
    _enums_: dict[type, tuple[str, ...]] = {
        PENALTY_TYPE: ("penaltyType",),
        INFRINGEMENT_TYPE: ("infringementType",),
    }
    _fields_ = [
        ("penaltyType",         DataTypes.UNSIGNED_INT8), # Penalty type – see Appendices
        ("infringementType",    DataTypes.UNSIGNED_INT8), # Infringement type – see Appendices
        ("vehicleIdx",          DataTypes.UNSIGNED_INT8), # Vehicle index of the car the penalty is applied to
        ("otherVehicleIdx",     DataTypes.UNSIGNED_INT8), # Vehicle index of the other car involved
        ("time",                DataTypes.UNSIGNED_INT8), # Time gained, or time spent doing action in seconds
        ("lapNum",              DataTypes.UNSIGNED_INT8), # Lap the penalty occurred on
        ("placesGained",        DataTypes.UNSIGNED_INT8), # Number of places gained by this
    ]

class SpeedTrap(DataTypes.STRUCTURE):
    _pack_ = 1 # !!REQUIRED - is required or error occurs - Buffer size too small (45 instead of at least 52 bytes)
    _fields_ = [
        ("vehicleIdx",                  DataTypes.UNSIGNED_INT8),     # Vehicle index of the vehicle triggering speed trap
        ("speed",                       DataTypes.FLOAT),             # Top speed achieved in kilometres per hour
        ("isOverallFastestInSession",   DataTypes.UNSIGNED_INT8),     # Overall fastest speed in session = 1, otherwise 0
        ("isDriverFastestInSession",    DataTypes.UNSIGNED_INT8),     # Fastest speed for driver in session = 1, otherwise 0
        ("fastestVehicleIdxInSession",  DataTypes.UNSIGNED_INT8),     # Vehicle index of the vehicle that is the fastest in this session
        ("fastestSpeedInSession",       DataTypes.FLOAT),             # Speed of the vehicle that is the fastest in this session
    ]

class StartLIghts(DataTypes.STRUCTURE):
    _fields_ = [
        ("numLights",   DataTypes.UNSIGNED_INT8)  # Number of lights showing
    ]

class DriveThroughPenaltyServed(DataTypes.STRUCTURE):
    _fields_ = [
        ("vehicleIdx",  DataTypes.UNSIGNED_INT8)  # Vehicle index of the vehicle serving drive through
    ]

class StopGoPenaltyServed(DataTypes.STRUCTURE):
    _fields_ = [
        ("vehicleIdx",  DataTypes.UNSIGNED_INT8),     # Vehicle index of the vehicle serving stop go
        ("stopTime",  DataTypes.FLOAT)                # Time spent serving stop go in seconds
    ]

class Flashback(DataTypes.STRUCTURE):
    _fields_ = [
        ("flashbackFrameIdentifier",    DataTypes.UNSIGNED_INT32),    # Frame identifier flashed back to
        ("flashbackSessionTime",        DataTypes.FLOAT),             # Session time flashed back to
    ]

class Buttons(DataTypes.STRUCTURE):
    _enums_: dict[type, tuple[str, ...]] = {
        BUTTON_FLAGS: ("m_buttonStatus",),
    }
    _fields_ = [
        ("m_buttonStatus",  DataTypes.UNSIGNED_INT32),    # Bit flags specifying which buttons are being pressed currently - see appendices
    ]

class Overtake(DataTypes.STRUCTURE):
    _fields_ = [
        ("overtakingVehicleIdx",        DataTypes.UNSIGNED_INT8), # Vehicle index of the vehicle overtaking
        ("beingOvertakenVehicleIdx",    DataTypes.UNSIGNED_INT8), # Vehicle index of the vehicle being overtaken
    ]

class SafetyCar(DataTypes.STRUCTURE):
    _fields_ = [
        ("safetyCarType",   DataTypes.UNSIGNED_INT8), # 0 = No Safety Car, 1 = Full Safety Car, 2 = Virtual Safety Car, 3 = Formation Lap Safety Car
        ("eventType",       DataTypes.UNSIGNED_INT8), # 0 = Deployed, 1 = Returning, 2 = Returned, 3 = Resume Race
    ]

class Collision(DataTypes.STRUCTURE):
    _fields_ = [
        ("vehicle1Idx", DataTypes.UNSIGNED_INT8), # Vehicle index of the first vehicle involved in the collision
        ("vehicle2Idx", DataTypes.UNSIGNED_INT8), # Vehicle index of the second vehicle involved in the collision
        ("severity",    DataTypes.UNSIGNED_INT8), # Severity of the collision -0 = low, 1 = medium, 2 = high
    ]

class EventDataDetails(DataTypes.UNION):
    _fields_ = [
        ("m_fastestLap",                FastestLap),
        ("m_retirement",                Retirement),
        ("m_DRSDisabled",               DRSDisabled),
        ("m_teamMateInPits",            TeamMateInPits),
        ("m_raceWinner",                RaceWinner),
        ("m_penalty",                   Penalty),
        ("m_speedTrap",                 SpeedTrap),
        ("m_startLights",               StartLIghts),
        ("m_driveThroughPenaltyServed", DriveThroughPenaltyServed),
        ("m_stopGoPenaltyServed",       StopGoPenaltyServed),
        ("m_flashback",                 Flashback),
        ("m_buttons",                   Buttons),
        ("m_overtake",                  Overtake),
        ("m_safetyCar",                 SafetyCar),
        ("m_collision",                 Collision),
    ]

class PacketEventData(DataTypes.STRUCTURE):
    _pack_ = 1 # !!REQUIRED - is required or error occurs - Buffer size too small (45 instead of at least 52 bytes)
    _enums_: dict[type, tuple[str, ...]] = {
        EVENT_STRING_CODE: ("m_eventStringCode",),
    }
    _union_discriminators_: dict[str, tuple[str, dict[str, str]]] = {
        "m_eventDetails": ("m_eventStringCode", {
            "FTLP": "m_fastestLap",
            "RTMT": "m_retirement",
            "DRSD": "m_DRSDisabled",
            "TMPT": "m_teamMateInPits",
            "RCWN": "m_raceWinner",
            "PENA": "m_penalty",
            "SPTP": "m_speedTrap",
            "STLG": "m_startLights",
            "DTSV": "m_driveThroughPenaltyServed",
            "SGSV": "m_stopGoPenaltyServed",
            "FLBK": "m_flashback",
            "BUTN": "m_buttons",
            "OVTK": "m_overtake",
            "SCAR": "m_safetyCar",
            "COLL": "m_collision",
        }),
    }
    _fields_ = [
        ("m_header",            PacketHeader),                      # Header
        ("m_eventStringCode",   DataTypes.CHAR * 4), # Event string code # Using 'CHAR' to skips the decoding process
        ("m_eventDetails",      EventDataDetails),                  # Event details - should be interpreted differently for each type
    ]


### Participants Packet -- Every 5 seconds -- 1470 bytes

class LiveryColour(DataTypes.STRUCTURE):
    _pack_ = 1
    _fields_ = [
        ("red",     DataTypes.UNSIGNED_INT8),
        ("green",   DataTypes.UNSIGNED_INT8),
        ("blue",    DataTypes.UNSIGNED_INT8),
    ]

class ParticipantData(DataTypes.STRUCTURE):
    _pack_ = 1 # !!REQUIRED - is required or error occurs - Buffer size too small (1350 instead of at least 1394 bytes)
    _enums_: dict[type, tuple[str, ...]] = {
        DRIVER_ID: ("m_driverId",),
        TEAM_ID: ("m_teamId",),
        NATIONALITY_ID: ("m_nationality",),
    }
    _fields_ = [
        ("m_aiControlled",      DataTypes.UNSIGNED_INT8),     # Whether the vehicle is AI (1) or Human (0) controlled
        ("m_driverId",          DataTypes.UNSIGNED_INT8),     # Driver id - see appendix, 255 if network human
        ("m_networkId",         DataTypes.UNSIGNED_INT8),     # Network id – unique identifier for network players
        ("m_teamId",            DataTypes.UNSIGNED_INT8),     # Team id - see appendix
        ("m_myTeam",            DataTypes.UNSIGNED_INT8),     # My team flag – 1 = My Team, 0 = otherwise
        ("m_raceNumber",        DataTypes.UNSIGNED_INT8),     # Race number of the car
        ("m_nationality",       DataTypes.UNSIGNED_INT8),     # Nationality of the driver
        ("m_name",              DataTypes.CHAR * 32),         # Name of participant in UTF-8 format – null terminated, Will be truncated with … (U+2026) if too long
        ("m_yourTelemetry",     DataTypes.UNSIGNED_INT8),     # The player's UDP setting, 0 = restricted, 1 = public
        ("m_showOnlineNames",   DataTypes.UNSIGNED_INT8),     # The player's show online names setting, 0 = off, 1 = on
        ("m_techLevel",         DataTypes.UNSIGNED_INT16),    # F1 World tech level
        ("m_platform",          DataTypes.UNSIGNED_INT8),     # 1 = Steam, 3 = PlayStation, 4 = Xbox, 6 = Origin, 255 = unknown
        ("m_numColours",        DataTypes.UNSIGNED_INT8),     # Number of colours valid for this car
        ("m_liveryColours",     LiveryColour * 4),                  # Colours for the car
    ]

class PacketParticipantsData(DataTypes.STRUCTURE):
    _pack_ = 1 # !!REQUIRED - is required or error occurs - Buffer size too small (1350 instead of at least 1394 bytes)
    _fields_ = [
        ("m_header",            PacketHeader),                      # Header
        ("m_numActiveCars",     DataTypes.UNSIGNED_INT8),     # Number of active cars in the data – should match number of cars on HUD
        ("m_participants",      ParticipantData * 24),
    ]


### Car Setups Packet -- 2 per second -- 1233 bytes

class CarSetupData(DataTypes.STRUCTURE):
    _pack_ = 1 # !!REQUIRED - is required or error occurs - Buffer size too small (1133 instead of at least 1268 bytes)
    _fields_ = [
        ("m_frontWing",                 DataTypes.UNSIGNED_INT8),     # Front wing aero
        ("m_rearWing",                  DataTypes.UNSIGNED_INT8),     # Rear wing aero
        ("m_onThrottle",                DataTypes.UNSIGNED_INT8),     # Differential adjustment on throttle (percentage)
        ("m_offThrottle",               DataTypes.UNSIGNED_INT8),     # Differential adjustment off throttle (percentage)
        ("m_frontCamber",               DataTypes.FLOAT),             # Front camber angle (suspension geometry)
        ("m_rearCamber",                DataTypes.FLOAT),             # Rear camber angle (suspension geometry)
        ("m_frontToe",                  DataTypes.FLOAT),             # Front toe angle (suspension geometry)
        ("m_rearToe",                   DataTypes.FLOAT),             # Rear toe angle (suspension geometry)
        ("m_frontSuspension",           DataTypes.UNSIGNED_INT8),     # Front suspension
        ("m_rearSuspension",            DataTypes.UNSIGNED_INT8),     # Rear suspension
        ("m_frontAntiRollBar",          DataTypes.UNSIGNED_INT8),     # Front anti-roll bar
        ("m_rearAntiRollBar",           DataTypes.UNSIGNED_INT8),     # Front anti-roll bar
        ("m_frontSuspensionHeight",     DataTypes.UNSIGNED_INT8),     # Front ride height
        ("m_rearSuspensionHeight",      DataTypes.UNSIGNED_INT8),     # Rear ride height
        ("m_brakePressure",             DataTypes.UNSIGNED_INT8),     # Brake pressure (percentage)
        ("m_brakeBias",                 DataTypes.UNSIGNED_INT8),     # Brake bias (percentage)
        ("m_engineBraking",             DataTypes.UNSIGNED_INT8),     # Engine braking (percentage)
        ("m_rearLeftTyrePressure",      DataTypes.FLOAT),             # Rear left tyre pressure (PSI)
        ("m_rearRightTyrePressure",     DataTypes.FLOAT),             # Rear right tyre pressure (PSI)
        ("m_frontLeftTyrePressure",     DataTypes.FLOAT),             # Front left tyre pressure (PSI)
        ("m_frontRightTyrePressure",    DataTypes.FLOAT),             # Front right tyre pressure (PSI)
        ("m_ballast",                   DataTypes.UNSIGNED_INT8),     # Ballast
        ("m_fuelLoad",                  DataTypes.FLOAT),             # Fuel load
    ]

class PacketCarSetupData(DataTypes.STRUCTURE):
    _pack_ = 1 # !!REQUIRED - is required or error occurs - Buffer size too small (1133 instead of at least 1268 bytes)
    _fields_ = [
        ("m_header",                PacketHeader),              # Header
        ("m_car_setups",            CarSetupData * 24),
        ("m_nextFrontWingValue",    DataTypes.FLOAT),     # Value of front wing after next pit stop - player only
    ]


### Car Telemetry Packet -- Rate as specified in menus -- 1448 bytes

class CarTelemetryData(DataTypes.STRUCTURE):
    _pack_ = 1 # !!REQUIRED - is required or error occurs - Buffer size too small (1352 instead of at least 1444 bytes)
    _enums_: dict[type, tuple[str, ...]] = {
        SURFACE_TYPE: ("m_surfaceType",),
    }
    _fields_ = [
        ("m_speed",                     DataTypes.UNSIGNED_INT16),        # Speed of car in kilometres per hour
        ("m_throttle",                  DataTypes.FLOAT),                 # Amount of throttle applied (0.0 to 1.0)
        ("m_steer",                     DataTypes.FLOAT),                 # Steering (-1.0 (full lock left) to 1.0 (full lock right))
        ("m_brake",                     DataTypes.FLOAT),                 # Amount of brake applied (0.0 to 1.0)
        ("m_clutch",                    DataTypes.UNSIGNED_INT8),         # Amount of clutch applied (0 to 100)
        ("m_gear",                      DataTypes.SIGNED_INT8),           # Gear selected (1-8, N=0, R=-1)
        ("m_engineRpm",                 DataTypes.UNSIGNED_INT16),        # Engine RPM
        ("m_drs",                       DataTypes.UNSIGNED_INT8),         # 0 = off, 1 = on
        ("m_revLightsPercent",          DataTypes.UNSIGNED_INT8),         # Rev lights indicator (percentage)
        ("m_revLightsBitValue",         DataTypes.UNSIGNED_INT16),        # Rev lights (bit 0 = leftmost LED, bit 14 = rightmost LED)
        ("m_brakesTemperature",         DataTypes.UNSIGNED_INT16 * 4),    # Brakes temperature (celsius)
        ("m_tyresSurfaceTemperature",   DataTypes.UNSIGNED_INT8 * 4),     # Tyres surface temperature (celsius)
        ("m_tyresInnerTemperature",     DataTypes.UNSIGNED_INT8 * 4),     # Tyres inner temperature (celsius)
        ("m_engineTemperature",         DataTypes.UNSIGNED_INT16),        # Engine temperature (celsius)
        ("m_tyresPressure",             DataTypes.FLOAT * 4),             # Tyres pressure (PSI)
        ("m_surfaceType",               DataTypes.UNSIGNED_INT8 * 4),     # Driving surface, see appendices
    ]

class PacketCarTelemetryData(DataTypes.STRUCTURE):
    _pack_ = 1 # !!REQUIRED - is required or error occurs - Buffer size too small (1352 instead of at least 1444 bytes)
    _fields_ = [
        ("m_header",                        PacketHeader),                      # Header
        ("m_carTelemetryData",              CarTelemetryData * 24),
        ("m_mfdPanelIndex",                 DataTypes.UNSIGNED_INT8),     # Index of MFD panel open - 255 = MFD closed, Single player, race – 0 = Car setup, 1 = Pits, 2 = Damage, 3 =  Engine, 4 = Temperatures - May vary depending on game mode
        ("m_mfdPanelIndexSecondaryPlayer",  DataTypes.UNSIGNED_INT8),     # See above
        ("m_suggestedGear",                 DataTypes.SIGNED_INT8),       # Suggested gear for the player (1-8), 0 if no gear suggested
    ]


### Car Status Packet -- Rate as specified in menus -- 1445 bytes

class CarStatusData(DataTypes.STRUCTURE):
    _pack_ = 1 # !!REQUIRED - is required or error occurs - Buffer size too small (1239 instead of at least 1440 bytes)
    _fields_ = [
        ("m_tractionControl",           DataTypes.UNSIGNED_INT8),     # Traction control - 0 = off, 1 = medium, 2 = full
        ("m_antiLockBrakes",            DataTypes.UNSIGNED_INT8),     # 0 (off) - 1 (on)
        ("m_fuelMix",                   DataTypes.UNSIGNED_INT8),     # Fuel mix - 0 = lean, 1 = standard, 2 = rich, 3 = max
        ("m_frontBrakeBias",            DataTypes.UNSIGNED_INT8),     # Front brake bias (percentage)
        ("m_pitLimiterStatus",          DataTypes.UNSIGNED_INT8),     # Pit limiter status - 0 = off, 1 = on
        ("m_fuelInTank",                DataTypes.FLOAT),             # Current fuel mass
        ("m_fuelCapacity",              DataTypes.FLOAT),             # Fuel capacity
        ("m_fuelRemainingLaps",         DataTypes.FLOAT),             # Fuel remaining in terms of laps (value on MFD)
        ("m_maxRpm",                    DataTypes.UNSIGNED_INT16),    # Cars max RPM, point of rev limiter
        ("m_idleRpm",                   DataTypes.UNSIGNED_INT16),    # Cars idle RPM
        ("m_maxGears",                  DataTypes.UNSIGNED_INT8),     # Maximum number of gears
        ("m_drsAllowed",                DataTypes.UNSIGNED_INT8),     # 0 = not allowed, 1 = allowed
        ("m_drsActivationDistance",     DataTypes.UNSIGNED_INT16),    # 0 = DRS not available, non-zero - DRS will be available in [X] metres
        ("m_actualTyreCompound",        DataTypes.UNSIGNED_INT8),     # F1 Modern - 16 = C5, 17 = C4, 18 = C3, 19 = C2, 20 = C1, 21 = C0, 22 = C6, 7 = inter, 8 = wet
                                                                            # F1 Classic - 9 = dry, 10 = wet
                                                                            # F2 – 11 = super soft, 12 = soft, 13 = medium, 14 = hard, 15 = wet
        ("m_visualTyreCompound",        DataTypes.UNSIGNED_INT8),     # F1 visual (can be different from actual compound) - 16 = soft, 17 = medium, 18 = hard, 7 = inter, 8 = wet
                                                                            # F1 Classic – same as above
                                                                            # F2 ‘20, 15 = wet, 19 – super soft, 20 = soft, 21 = medium, 22 = hard
        ("m_tyresAgeLaps",              DataTypes.UNSIGNED_INT8),     # Age in laps of the current set of tyres
        ("m_vehicleFiaFlags",           DataTypes.SIGNED_INT8),       # -1 = invalid/unknown, 0 = none, 1 = green, 2 = blue, 3 = yellow
        ("m_enginePowerICE",            DataTypes.FLOAT),             # Engine power output of ICE (W)
        ("m_enginePowerMGUK",           DataTypes.FLOAT),             # Engine power output of MGU-K (W)
        ("m_ersStoreEnergy",            DataTypes.FLOAT),             # ERS energy store in Joules
        ("m_ersDeployMode",             DataTypes.UNSIGNED_INT8),     # ERS deployment mode, 0 = none, 1 = medium, 2 = hotlap, 3 = overtake
        ("m_ersHarvestedThisLapMguk",   DataTypes.FLOAT),             # ERS energy harvested this lap by MGU-K
        ("m_ersHarvestedThisLapMguh",   DataTypes.FLOAT),             # ERS energy harvested this lap by MGU-H
        ("m_ersHarvestedLimitPerLap",   DataTypes.FLOAT),             # ERS energy harvestlimit for this lap
        ("m_ersDeployedThisLap",        DataTypes.FLOAT),             # ERS energy deployed this lap
        ("m_networkPaused",             DataTypes.UNSIGNED_INT8),     # Whether the car is paused in a network game
    ]

class PacketCarStatusData(DataTypes.STRUCTURE):
    _pack_ = 1 # !!REQUIRED - is required or error occurs - Buffer size too small (1239 instead of at least 1440 bytes)
    _fields_ = [
        ("m_header",        PacketHeader),          # Header
        ("m_carStatusData", CarStatusData * 24),
    ]


### Final Classification Packet -- Once at the end of a race -- 1134 bytes

class FinalClassificationData(DataTypes.STRUCTURE):
    _pack_ = 1 # !!REQUIRED - is required or error occurs - Buffer size too small (1020 instead of at least 1264 bytes)
    _fields_ = [
        ("m_position",          DataTypes.UNSIGNED_INT8),         # Finishing position
        ("m_numLaps",           DataTypes.UNSIGNED_INT8),         # Number of laps completed
        ("m_gridPosition",      DataTypes.UNSIGNED_INT8),         # Grid position of the car
        ("m_points",            DataTypes.UNSIGNED_INT8),         # Number of points scored
        ("m_numPitStops",       DataTypes.UNSIGNED_INT8),         # Number of pit stops made
        ("m_resultStatus",      DataTypes.UNSIGNED_INT8),         # Result status - 0 = invalid, 1 = inactive, 2 = active, 3 = finished, 4 = didnotfinish, 5 = disqualified, 6 = not classified, 7 = retired
        ("m_resultReason",      DataTypes.UNSIGNED_INT8),         # Result reason - 0 = invalid, 1 = retired, 2 = finished, 3 = terminal damage, 4 = inactive, 5 = not enough laps completed, 6 = black flagged, 7 = red flagged, 8 = mechanical failure, 9 = session skipped, 10 = session simulated
        ("m_bestLapTimeInMs",   DataTypes.UNSIGNED_INT32),        # Best lap time of the session in milliseconds
        ("m_totalRaceTime",     DataTypes.DOUBLE),                # Total race time in seconds without penalties
        ("m_penaltiesTime",     DataTypes.UNSIGNED_INT8),         # Total penalties accumulated in seconds
        ("m_numPenalties",      DataTypes.UNSIGNED_INT8),         # Number of penalties applied to this driver
        ("m_numTyreStints",     DataTypes.UNSIGNED_INT8),         # Number of tyres stints up to maximum
        ("m_tyreStintsActual",  DataTypes.UNSIGNED_INT8 * 8),     # Actual tyres used by this driver
        ("m_tyreStintsVisual",  DataTypes.UNSIGNED_INT8 * 8),     # Visual tyres used by this driver
        ("tyreStintsEndLaps",   DataTypes.UNSIGNED_INT8 * 8),     # The lap number stints end on
    ]

class PacketFinalClassificationData(DataTypes.STRUCTURE):
    _pack_ = 1 # !!REQUIRED - is required or error occurs - Buffer size too small (1020 instead of at least 1264 bytes)
    _array_counts_ = {
        "m_classificationData": "m_numCars",
    }
    _fields_ = [
        ("m_header",                PacketHeader),                      # Header
        ("m_numCars",               DataTypes.UNSIGNED_INT8),     # Number of cars in the final classification
        ("m_classificationData",    FinalClassificationData * 24),
    ]


### Lobby Info Packet -- Two every second when in the lobby -- 1062 bytes

class LobbyInfoData(DataTypes.STRUCTURE):
    _pack_ = 1
    _enums_: dict[type, tuple[str, ...]] = {
        TEAM_ID: ("m_teamId",),
        NATIONALITY_ID: ("m_nationality",),
    }
    _fields_ = [
        ("m_aiControlled",      DataTypes.UNSIGNED_INT8),     # Whether the vehicle is AI (1) or Human (0) controlled
        ("m_teamId",            DataTypes.UNSIGNED_INT8),     # Team id - see appendix (255 if no team currently selected)
        ("m_nationality",       DataTypes.UNSIGNED_INT8),     # Nationality of the driver
        ("m_platform",          DataTypes.UNSIGNED_INT8),     # 1 = Steam, 3 = PlayStation, 4 = Xbox, 6 = Origin, 255 = unknown
        ("m_name",              DataTypes.CHAR * 32),         # Name of participant in UTF-8 format – null terminated Will be truncated with ... (U+2026) if too long
        ("m_carNumber",         DataTypes.UNSIGNED_INT8),     # Car number of the player
        ("m_yourTelemetry",     DataTypes.UNSIGNED_INT8),     # The player's UDP setting, 0 = restricted, 1 = public
        ("m_showOnlineNames",   DataTypes.UNSIGNED_INT8),     # The player's show online names setting, 0 = off, 1 = on
        ("m_techLevel",         DataTypes.UNSIGNED_INT16),    # F1 World tech level
        ("m_readyStatus",       DataTypes.UNSIGNED_INT8),     # 0 = not ready, 1 = ready, 2 = spectating
    ]

class PacketLobbyInfoData(DataTypes.STRUCTURE):
    _array_counts_ = {
        "m_lobbyPlayers": "m_numPlayers",
    }
    _fields_ = [
        ("m_header",        PacketHeader),                      # Header Packet specific data
        ("m_numPlayers",    DataTypes.UNSIGNED_INT8),     # Number of players in the lobby data
        ("m_lobbyPlayers",  LobbyInfoData * 24),
    ]


### Car Damage Packet -- 10 per second -- 1133 bytes

class CarDamageData(DataTypes.STRUCTURE):
    _pack_ = 1 # !!REQUIRED - is required or error occurs - Buffer size too small (953 instead of at least 1000 bytes)
    _fields_ = [
        ("m_tyresWear",             DataTypes.FLOAT * 4),             # Tyre wear (percentage)
        ("m_tyresDamage",           DataTypes.UNSIGNED_INT8 * 4),     # Tyre damage (percentage)
        ("m_brakesDamage",          DataTypes.UNSIGNED_INT8 * 4),     # Brakes damage (percentage)
        ("m_tyreBlisters",          DataTypes.UNSIGNED_INT8 * 4),     # Tyre blisters value (percentage)
        ("m_frontLeftWingDamage",   DataTypes.UNSIGNED_INT8),         # Front left wing damage (percentage)
        ("m_frontRightWingDamage",  DataTypes.UNSIGNED_INT8),         # Front right wing damage (percentage)
        ("m_rearWingDamage",        DataTypes.UNSIGNED_INT8),         # Rear wing damage (percentage)
        ("m_floorDamage",           DataTypes.UNSIGNED_INT8),         # Floor damage (percentage)
        ("m_diffuserDamage",        DataTypes.UNSIGNED_INT8),         # Diffuser damage (percentage)
        ("m_sidepodDamage",         DataTypes.UNSIGNED_INT8),         # Sidepod damage (percentage)
        ("m_drsFault",              DataTypes.UNSIGNED_INT8),         # Indicator for DRS fault, 0 = OK, 1 = fault
        ("m_ersFault",              DataTypes.UNSIGNED_INT8),         # Indicator for ERS fault, 0 = OK, 1 = fault
        ("m_gearBoxDamage",         DataTypes.UNSIGNED_INT8),         # Gear box damage (percentage)
        ("m_engineDamage",          DataTypes.UNSIGNED_INT8),         # Engine damage (percentage)
        ("m_engineMguhwear",        DataTypes.UNSIGNED_INT8),         # Engine wear MGU-H (percentage)
        ("m_engineEswear",          DataTypes.UNSIGNED_INT8),         # Engine wear ES (percentage)
        ("m_engineCewear",          DataTypes.UNSIGNED_INT8),         # Engine wear CE (percentage)
        ("m_engineIcewear",         DataTypes.UNSIGNED_INT8),         # Engine wear ICE (percentage)
        ("m_engineMgukwear",        DataTypes.UNSIGNED_INT8),         # Engine wear MGU-K (percentage)
        ("m_engineTcwear",          DataTypes.UNSIGNED_INT8),         # Engine wear TC (percentage)
        ("m_engineBlown",           DataTypes.UNSIGNED_INT8),         # Engine blown, 0 = OK, 1 = fault
        ("m_engineSeized",          DataTypes.UNSIGNED_INT8),         # Engine seized, 0 = OK, 1 = fault
    ]

class PacketCarDamageData(DataTypes.STRUCTURE):
    _pack_ = 1 # !!REQUIRED - is required or error occurs - Buffer size too small (953 instead of at least 1000 bytes)
    _fields_ = [
        ("m_header",            PacketHeader),          # Header
        ("m_carDamageData",     CarDamageData * 24),
    ]


### Session History Packet -- 20 per second but cycling through cars -- 1460 bytes

class LapHistoryData(DataTypes.STRUCTURE):
    _pack_ = 1 # !!REQUIRED - is required or error occurs - Buffer size too small (1460 instead of at least 1660 bytes)
    _fields_ = [
        ("m_lapTimeInMs",           DataTypes.UNSIGNED_INT32),    # Lap time in milliseconds
        ("m_sector1TimeInMs",       DataTypes.UNSIGNED_INT16),    # Sector 1 time in milliseconds
        ("m_sector1TimeMinutes",    DataTypes.UNSIGNED_INT8),     # Sector 1 whole minute part
        ("m_sector2TimeInMs",       DataTypes.UNSIGNED_INT16),    # Sector 2 time in millisecond
        ("m_sector2TimeMinutes",    DataTypes.UNSIGNED_INT8),     # Sector 2 whole minute part
        ("m_sector3TimeInMs",       DataTypes.UNSIGNED_INT16),    # Sector 3 time in milliseconds
        ("m_sector3TimeMinutes",    DataTypes.UNSIGNED_INT8),     # Sector 3 whole minute part
        ("m_lapValidBitFlags",      DataTypes.UNSIGNED_INT8),     # 0x01 bit set-lap valid, 0x02 bit set-sector 1 valid, 0x04 bit set-sector 2 valid, 0x08 bit set-sector 3 valid
    ]

class TyreStintHistoryData(DataTypes.STRUCTURE):
    _pack_ = 1 # !!REQUIRED - is required or error occurs - Buffer size too small (1460 instead of at least 1660 bytes)
    _fields_ = [
        ("m_endLap",                DataTypes.UNSIGNED_INT8),     # Lap the tyre usage ends on (255 of current tyre)
        ("m_tyreActualCompound",    DataTypes.UNSIGNED_INT8),     # Actual tyres used by this driver
        ("m_tyreVisualCompound",    DataTypes.UNSIGNED_INT8),     # Visual tyres used by this driver
    ]

class PacketSessionHistoryData(DataTypes.STRUCTURE):
    _pack_ = 1 # !!REQUIRED - is required or error occurs - Buffer size too small (1460 instead of at least 1660 bytes)
    _array_counts_ = {
        "m_lapHistoryData": "m_numLaps",
        "m_tyreStintsHistoryData": "m_numTyreStints",
    }
    _fields_ = [
        ("m_header",                    PacketHeader),                      # Header
        ("m_carIdx",                    DataTypes.UNSIGNED_INT8),     # Index of the car this lap data relates to
        ("m_numLaps",                   DataTypes.UNSIGNED_INT8),     # Num laps in the data (including current partial lap)
        ("m_numTyreStints",             DataTypes.UNSIGNED_INT8),     # Number of tyre stints in the data
        ("m_bestLapTimeLapNum",         DataTypes.UNSIGNED_INT8),     # Lap the best lap time was achieved on
        ("m_bestSector1LapNum",         DataTypes.UNSIGNED_INT8),     # Lap the best Sector 1 time was achieved on
        ("m_bestSector2LapNum",         DataTypes.UNSIGNED_INT8),     # Lap the best Sector 2 time was achieved on
        ("m_bestSector3LapNum",         DataTypes.UNSIGNED_INT8),     # Lap the best Sector 3 time was achieved on
        ("m_lapHistoryData",            LapHistoryData * 100),              # 100 laps of data max
        ("m_tyreStintsHistoryData",     TyreStintHistoryData * 8),
    ]


### Tyre Set Packet -- 20 per second but cycling through cars -- 231 bytes

class TyreSetData(DataTypes.STRUCTURE):
    _pack_ = 1 # !!REQUIRED - is required or error occurs - Buffer size too small (231 instead of at least 272 bytes)
    _fields_ = [
        ("m_actualTyreCompound",    DataTypes.UNSIGNED_INT8),     # Actual tyre compound used
        ("m_visualTyreCompound",    DataTypes.UNSIGNED_INT8),     # Visual tyre compound used
        ("m_wear",                  DataTypes.UNSIGNED_INT8),     # Tyre wear (percentage)
        ("m_available",             DataTypes.UNSIGNED_INT8),     # Whether this set is currently available
        ("m_recommendedSession",    DataTypes.UNSIGNED_INT8),     # Recommended session for tyre set
        ("m_lifeSpan",              DataTypes.UNSIGNED_INT8),     # Laps left in this tyre set
        ("m_usableLife",            DataTypes.UNSIGNED_INT8),     # Max number of laps recommended for this compound
        ("m_lapDeltaTime",          DataTypes.SIGNED_INT16),      # Lap delta time in milliseconds compared to fitted set
        ("m_fitted",                DataTypes.UNSIGNED_INT8),     # Whether the set is fitted or not
    ]

class PacketTyreSetsData(DataTypes.STRUCTURE):
    _pack_ = 1 # !!REQUIRED - is required or error occurs - Buffer size too small (231 instead of at least 272 bytes)
    _fields_ = [
        ("m_header",        PacketHeader),                  # Header
        ("m_carIdx",        DataTypes.UNSIGNED_INT8),       # Index of the car this data relates to
        ("m_tyreSetData",   TyreSetData * 20),              # 13 (dry) + 7 (wet)
        ("m_fittedIdx",     DataTypes.UNSIGNED_INT8),       # Index into array of fitted tyre
    ]


### Motion Ex Packet -- Rate as specified in menus -- 273 bytes

class PacketMotionExData(DataTypes.STRUCTURE):
    _pack_ = 1 # !!REQUIRED - is required or error occurs - Buffer size too small
    _fields_ = [
        ("m_header",    PacketHeader),  # Header
        # Extra player car ONLY data
        ("m_suspensionPosition",        DataTypes.FLOAT * 4),     # Note: All wheel arrays have the following order:
        ("m_suspensionVelocity",        DataTypes.FLOAT * 4),     # RL, RR, FL, FR
        ("m_suspensionAcceleration",    DataTypes.FLOAT * 4),     # RL, RR, FL, FR
        ("m_wheelSpeed",                DataTypes.FLOAT * 4),     # Speed of each wheel
        ("m_wheelSlipRatio",            DataTypes.FLOAT * 4),     # Slip ratio for each wheel
        ("m_wheelSlipAngle",            DataTypes.FLOAT * 4),     # Slip angles for each wheel
        ("m_wheelLatForce",             DataTypes.FLOAT * 4),     # Lateral forces for each wheel
        ("m_wheelLongForce",            DataTypes.FLOAT * 4),     # Longitudinal forces for each wheel
        ("m_heightOfCOGAboveGround",    DataTypes.FLOAT),         # Height of centre of gravity above ground
        ("m_localVelocityX",            DataTypes.FLOAT),         # Velocity in local space – metres/s
        ("m_localVelocityY",            DataTypes.FLOAT),         # Velocity in local space
        ("m_localVelocityZ",            DataTypes.FLOAT),         # Velocity in local space
        ("m_angularVelocityX",          DataTypes.FLOAT),         # Angular velocity x-component – metres/s
        ("m_angularVelocityY",          DataTypes.FLOAT),         # Angular velocity y-component
        ("m_angularVelocityZ",          DataTypes.FLOAT),         # Angular velocity z-component
        ("m_angularAccelerationX",      DataTypes.FLOAT),         # Angular acceleration x-component – metres/s
        ("m_angularAccelerationY",      DataTypes.FLOAT),         # Angular acceleration y-component
        ("m_angularAccelerationZ",      DataTypes.FLOAT),         # Angular acceleration z-component
        ("m_frontWheelsAngle",          DataTypes.FLOAT),         # Current front wheels angle in radians
        ("m_wheelVertForce",            DataTypes.FLOAT * 4),     # Vertical forces for each wheel
        ("m_frontAeroHeight",           DataTypes.FLOAT),         # Front plank edge height above road surface
        ("m_rearAeroHeight",            DataTypes.FLOAT),         # Rear plank edge height above road surface
        ("m_frontRollAngle",            DataTypes.FLOAT),         # Roll angle of the front suspension
        ("m_rearRollAngle",             DataTypes.FLOAT),         # Roll angle of the rear suspension
        ("m_chassisYaw",                DataTypes.FLOAT),         # Yaw angle of the chassis relative to the direction of motion - radians
        ("m_chassisPitch",              DataTypes.FLOAT),         # Pitch angle of the chassis relative to the direction of motion – radians
        ("m_wheelCamber",               DataTypes.FLOAT * 4),     # Camber of each wheel in radians
        ("m_wheelCamberGain",           DataTypes.FLOAT * 4),     # Camber gain for each wheel in radians, difference between active camber and dynamic camber
    ]


### Time Trial Packet -- 1 per second, only in time trial -- 104 bytes

class TimeTrialDataSet(DataTypes.STRUCTURE):
    _pack_ = 1 # !!REQUIRED - is required or error occurs - Buffer size too small (101 instead of at least 116 bytes)
    _enums_: dict[type, tuple[str, ...]] = {
        TEAM_ID: ("m_teamId",),
    }
    _fields_ = [
        ("m_carIdx",                DataTypes.UNSIGNED_INT8),     # Index of the car this data relates to
        ("m_teamId",                DataTypes.UNSIGNED_INT16),     # Team id - see appendix
        ("m_lapTimeInMS",           DataTypes.UNSIGNED_INT32),    # Lap time in milliseconds
        ("m_sector1TimeInMS",       DataTypes.UNSIGNED_INT32),    # Sector 1 time in milliseconds
        ("m_sector2TimeInMS",       DataTypes.UNSIGNED_INT32),    # Sector 2 time in milliseconds
        ("m_sector3TimeInMS",       DataTypes.UNSIGNED_INT32),    # Sector 3 time in milliseconds
        ("m_tractionControl",       DataTypes.UNSIGNED_INT8),     # 0 = off, 1 = medium, 2 = full
        ("m_gearboxAssist",         DataTypes.UNSIGNED_INT8),     # 1 = manual, 2 = manual & suggested gear, 3 = auto
        ("m_antiLockBrakes",        DataTypes.UNSIGNED_INT8),     # 0 (off) - 1 (on)
        ("m_equalCarPerformance",   DataTypes.UNSIGNED_INT8),     # 0 = Realistic, 1 = Equal
        ("m_customSetup",           DataTypes.UNSIGNED_INT8),     # 0 = No, 1 = Yes
        ("m_valid",                 DataTypes.UNSIGNED_INT8),     # 0 = invalid, 1 = valid
    ]

class PacketTimeTrialData(DataTypes.STRUCTURE):
    _pack_ = 1 # !!REQUIRED - is required or error occurs - Buffer size too small (101 instead of at least 116 bytes)
    _fields_ = [
        ("m_header",                    PacketHeader),      # Header
        ("m_playerSessionBestDataSet",  TimeTrialDataSet),  # Player session best data set
        ("m_personalBestDataSet",       TimeTrialDataSet),  # Personal best data set
        ("m_rivalDataSet",              TimeTrialDataSet),  # Rival data set
    ]


### Lap Positions Packet -- 1 per second -- 1231 bytes

class PacketLapPositionsData(DataTypes.STRUCTURE):
    _pack_ = 1
    _array_counts_ = {
        "m_positionForVehicleIdx": "m_numLaps",
    }
    _fields_ = [
        ("m_header",                    PacketHeader),                              # Header
        ("m_numLaps",                   DataTypes.UNSIGNED_INT8),             # Number of laps in the data
        ("m_lapStart",                  DataTypes.UNSIGNED_INT8),             # Index of the lap where the data starts, 0 indexed
        ("m_positionForVehicleIdx",     DataTypes.UNSIGNED_INT8 * 50 * 24),   # Array holding the position of the car in a given lap, 0 if no record
    ]


### Car Telemetry 2 Packet -- Rate as specified in menus -- 269 bytes

class CarTelemetry2Data(DataTypes.STRUCTURE):
    _pack_ = 1
    _fields_ = [
        ("m_activeAeroMode",                DataTypes.UNSIGNED_INT8),     # 0 = Corner mode, 1 = Straight mode
        ("m_activeAeroAvailable",           DataTypes.UNSIGNED_INT8),     # 0 = not available, 1 = available
        ("m_activeAeroActivationDistance",  DataTypes.UNSIGNED_INT16),    # 0 = Active aero not available, non-zero – Active aero will be available in [X] metres
        ("m_overtakeAvailable",             DataTypes.UNSIGNED_INT8),     # 0 = not available, 1 = available
        ("m_overtakeActive",                DataTypes.UNSIGNED_INT8),     # 0 = not active, 1 = active
        ("m_overtakeActivationDistance",    DataTypes.UNSIGNED_INT16),    # 0 = Overtake Mode not available, non-zero – Overtake Mode will be available in [X] metres
        ("m_2026Regulations",               DataTypes.UNSIGNED_INT8),     # 0 = vehicle conforms to pre-2026, 1 = 2026 regulations applicable
        ("m_drivingWrongWay",               DataTypes.UNSIGNED_INT8),     # Whether the car is driving the wrong way
    ]

class PacketCarTelemetry2Data(DataTypes.STRUCTURE):
    _pack_ = 1
    _fields_ = [
        ("m_header",            PacketHeader),              # Header
        ("m_carTelemetry2Data", CarTelemetry2Data * 24),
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
    headerInfo: type | None = PacketHeader
    packetIDAttribute: str | None = "m_packetId"
    
    # use for shared memory
    allSharedMemoryNames: str | None | dict[str, str] = None
    
    #    Common data attributes
    commonFieldMap = {
        "speed": "m_carTelemetryData[m_header.m_playerCarIndex].m_speed",
        "engineRPM": "m_carTelemetryData[m_header.m_playerCarIndex].m_engineRpm",
        "gear": "m_carTelemetryData[m_header.m_playerCarIndex].m_gear",
        "throttle": "m_carTelemetryData[m_header.m_playerCarIndex].m_throttle",
        "brake": "m_carTelemetryData[m_header.m_playerCarIndex].m_brake",
        "clutch": "m_carTelemetryData[m_header.m_playerCarIndex].m_clutch",
        "steering": "m_carTelemetryData[m_header.m_playerCarIndex].m_steer",
    }
    
    # standard packet info
    packetInfo: dict[int, tuple[type, ...]] = {
        0: (PacketMotionData,),                 # Contains all motion data for player’s car – only sent while player is in control
        1: (PacketSessionData,),                # Data about the session – track, time left
        2: (PacketLapData,),                    # Data about all the lap times of cars in the session
        3: (PacketEventData,),                  # Various notable events that happen during a session
        4: (PacketParticipantsData,),           # List of participants in the session, mostly relevant for multiplayer
        5: (PacketCarSetupData,),               # Packet detailing car setups for cars in the race
        6: (PacketCarTelemetryData,),           # Telemetry data for all cars
        7: (PacketCarStatusData,),              # Status data for all cars
        8: (PacketFinalClassificationData,),    # Final classification confirmation at the end of a race
        9: (PacketLobbyInfoData,),              # Information about players in a multiplayer lobby
        10: (PacketCarDamageData,),             # Damage status for all cars
        11: (PacketSessionHistoryData,),        # Lap and tyre data for session
        12: (PacketTyreSetsData,),              # Extended tyre set data
        13: (PacketMotionExData,),              # Extended motion data for player car
        14: (PacketTimeTrialData,),             # Time Trial specific data
        15: (PacketLapPositionsData,),          # Lap positions on each lap so a chart can be constructed
        16: (PacketCarTelemetry2Data,),         # Additional telemetry data for all cars
    }

