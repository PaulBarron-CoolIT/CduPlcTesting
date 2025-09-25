from enum import Enum

defaultSecondarySupplyPressure = 6900
defaultSecondaryReturnPressure = 8000
defaultPrimarySupplyPressure = 6700
defaultPrimaryReturnPressure = 5600

defaultSecondaryReturnTemp = 1300
defaultSecondarySupplyTemp = 1020
defaultPrimaryReturnTemp = 644
defaultPrimarySupplyTemp = 590
defaultSupplyThermowell = 1020

defaultFlowSecondary = 425
defaultFlowPrimary = 450

defaultHumidity = 250
defaultTemp = 400

host_ip = "192.168.45.48" # "192.168.1.2" # 
opc_port = 48020
login_host = "https://" + host_ip
login_account = "CoolIT"
login_password = "CITRDFSH567"



# Redfish stuff
pathRoot = "/redfish/v1/"
pathFlowSetpoint = "Chassis/CHxChassis/Controls/FlowSetpoint"
pathDpSetpoint = "Chassis/CHxChassis/Controls/DPSetpoint"
pathTempSetpoint = "Chassis/CHxChassis/Controls/TemperatureSetpoint"

bodyEnabled = {"Mode": "Enabled"}
bodyDisabled = {"Mode": "Disabled"}

automaticState = "Automatic"
disabledState = "Disabled"


class SimulatedTemps(Enum):
    TT01 = 0
    TT02 = 1
    TT31 = 2
    TT41 = 3
    TT61 = 4
    TT62 = 5
    TT51 = 6
    TT52 = 7
    TT45 = 8


class SimulatedPressures(Enum):
    PT01 = 0
    PT02 = 1
    PT31 = 2
    PT41 = 3
    PT32 = 4
    PT42 = 5
    PT21 = 6
    PT11 = 7
    PT51 = 8
    PT52 = 9
    PT53 = 10
    PT61 = 11
    PT62 = 12


class SimulatedAir(Enum):
    humidity = 0
    temp = 1


class SimulatedFlows(Enum):
    FT01 = 0
    FT61 = 1


class SimulatedDigitals(Enum):
    LT11 = 0
    LT12 = 1
    LT31 = 2
    LT13 = 4
    LD01 = 5
    AcPower = 8
    DcPower = 9
    LD02 = 11


class VfdCommStatus(Enum):
    Vfd31 = 0
    Vfd41 = 1


class VfdData(Enum):
    Vfd31_StatusWord = 0
    Vfd41_StatusWord = 1
    Vfd31_ActualSpeed = 2
    Vfd41_ActualSpeed = 3
    Vfd31_Amps_2dec = 4
    Vfd41_Amps_2dec = 5
    Vfd31_TempPctFaultLim_0dec = 6
    Vfd41_TempPctFaultLim_0dec = 7
    Vfd31_Runtime_Days_0dec = 8
    Vfd41_Runtime_Days_0dec = 9
    Vfd31_SpeedScaling_46_01_RPM_0dec = 10
    Vfd31_SpeedScaling_46_02_Hz_1dec = 11


# class BmsHoldRegisterAddress(Enum):
    # Int 16s, read only
    Status = 0
    GroupStatus = 1
    TT01 = 2
    TT02 = 3
    TT31 = 4
    TT41 = 5
    TT61 = 6
    TT62 = 7
    TT51 = 8
    TT52 = 9
    TT45 = 10
    PT01 = 11
    PT02 = 12
    PT31 = 13
    PT41 = 14
    PT32 = 15
    PT42 = 16
    PT21 = 17
    PT11 = 18
    PT51 = 19
    PT52 = 20
    PT53 = 21
    PT61 = 22
    PT62 = 23
    TT01_TT02 = 24
    TT31_TT41 = 25
    TT61_TT62 = 26
    TT51_TT52 = 27
    PT01_PT02 = 28
    PT32_PT42 = 29
    PT61_PT62 = 30
    PT51_PT52 = 31
    PT31_PT41 = 312
    Filter31_41DP = 33
    Filter53DP = 34
    SecondaryDP = 35
    PrimaryDP = 36
    FT01 = 37
    FT61 = 38
    P31SpeedPercentage = 39
    P41SpeedPercentage = 40
    FCV61FlowPercentage = 41
    FCV61OpenPercentage = 42
    FT61v = 43
    FT61_FT61v = 44
    PumpControlType = 45
    CoolingCapacity = 46
    spare3 = 47
    spare4 = 48
    AirHumidity = 49
    AirTemperature = 50

    # Int 32s, read only
    P31Runtime = 51
    P41Runtime = 53
    ControllerUptime = 55
    GroupTotalFlow = 57
    GroupAvgDP = 59

    # Int 16
    ProgramVer = 61

    # Int 32, read/write
    SecondaryTempSP = 200
    SecondaryDpSP = 201
    SecondaryFlowSP = 202
    BmsTempUnits = 203
    BmsPressureUnits = 204
    BmsFlowUnits = 205


# class TestAutomationHoldRegisterAddress(Enum):
    buttonLocalCDUEnable_coil11Address = 400  # r/w
    setupDisplay_hmiFollowsBms_coil12Address = 401  # r/w

    ReservoirLevel = 730
    ActiveControlModePumps = 731
    ActiveControlModeValve = 732
    ActiveControlModesystemFillPump = 733

    ControlTypePumps = 750
    ManualModeValveFlowPercent = 751
    ManualModeP31SpeedPercent = 752
    ManualModeP41SpeedPercent = 753
    P11FillPressureCDUOn = 754
    P11FillHysteresisCDUOn = 755
    P11FillPressureCDUOff = 756

    UnitSerialNumber = 770  # 770-772
    PlcSerialNumber = 773  # 773-780
