import pytest
import pytest_asyncio
from time import sleep
import constants as c
from cdu import CDU
import test_Redfish as rf

cdu = CDU()


@pytest_asyncio.fixture(scope="session")
async def setup_redfish():
    rf.myRedfish.connect()


@pytest_asyncio.fixture(scope="function")
async def setup():
    await cdu.setSimulatedInt(
        "pressures", c.SimulatedPressures.PT01.value, c.defaultSecondarySupplyPressure
    )
    await cdu.setSimulatedInt(
        "pressures", c.SimulatedPressures.PT02.value, c.defaultSecondarySupplyPressure
    )
    await cdu.setSimulatedInt(
        "pressures", c.SimulatedPressures.PT32.value, c.defaultSecondaryReturnPressure
    )
    await cdu.setSimulatedInt(
        "pressures", c.SimulatedPressures.PT42.value, c.defaultSecondaryReturnPressure
    )
    await cdu.setSimulatedInt(
        "pressures", c.SimulatedPressures.PT51.value, c.defaultPrimarySupplyPressure
    )
    await cdu.setSimulatedInt(
        "pressures", c.SimulatedPressures.PT52.value, c.defaultPrimarySupplyPressure
    )
    await cdu.setSimulatedInt(
        "pressures", c.SimulatedPressures.PT61.value, c.defaultPrimaryReturnPressure
    )
    await cdu.setSimulatedInt(
        "pressures", c.SimulatedPressures.PT62.value, c.defaultPrimaryReturnPressure
    )

    await cdu.setSimulatedInt(
        "rtds", c.SimulatedTemps.TT01.value, c.defaultSecondaryReturnTemp
    )
    await cdu.setSimulatedInt(
        "rtds", c.SimulatedTemps.TT02.value, c.defaultSecondaryReturnTemp
    )
    await cdu.setSimulatedInt(
        "rtds", c.SimulatedTemps.TT31.value, c.defaultSecondarySupplyTemp
    )
    await cdu.setSimulatedInt(
        "rtds", c.SimulatedTemps.TT41.value, c.defaultSecondarySupplyTemp
    )
    await cdu.setSimulatedInt(
        "rtds", c.SimulatedTemps.TT61.value, c.defaultPrimaryReturnTemp
    )
    await cdu.setSimulatedInt(
        "rtds", c.SimulatedTemps.TT62.value, c.defaultPrimaryReturnTemp
    )
    await cdu.setSimulatedInt(
        "rtds", c.SimulatedTemps.TT51.value, c.defaultPrimarySupplyTemp
    )
    await cdu.setSimulatedInt(
        "rtds", c.SimulatedTemps.TT52.value, c.defaultPrimarySupplyTemp
    )

    await cdu.setSimulatedInt(
        "flow", c.SimulatedFlows.FT01.value, c.defaultFlowSecondary
    )
    await cdu.setSimulatedInt("flow", c.SimulatedFlows.FT61.value, c.defaultFlowPrimary)

    await cdu.setSimulatedInt("air", c.SimulatedAir.humidity.value, c.defaultHumidity)
    await cdu.setSimulatedInt("air", c.SimulatedAir.temp.value, c.defaultTemp)

    sleep(1)
    await cdu.setAckAndClearAlarms()
    sleep(1)

    yield

    await cdu.setSimulatedInt(
        "pressures", c.SimulatedPressures.PT01.value, c.defaultSecondarySupplyPressure
    )
    await cdu.setSimulatedInt(
        "pressures", c.SimulatedPressures.PT02.value, c.defaultSecondarySupplyPressure
    )
    await cdu.setSimulatedInt(
        "pressures", c.SimulatedPressures.PT32.value, c.defaultSecondaryReturnPressure
    )
    await cdu.setSimulatedInt(
        "pressures", c.SimulatedPressures.PT42.value, c.defaultSecondaryReturnPressure
    )
    await cdu.setSimulatedInt(
        "pressures", c.SimulatedPressures.PT51.value, c.defaultPrimarySupplyPressure
    )
    await cdu.setSimulatedInt(
        "pressures", c.SimulatedPressures.PT52.value, c.defaultPrimarySupplyPressure
    )
    await cdu.setSimulatedInt(
        "pressures", c.SimulatedPressures.PT61.value, c.defaultPrimaryReturnPressure
    )
    await cdu.setSimulatedInt(
        "pressures", c.SimulatedPressures.PT62.value, c.defaultPrimaryReturnPressure
    )

    await cdu.setSimulatedInt(
        "rtds", c.SimulatedTemps.TT01.value, c.defaultSecondaryReturnTemp
    )
    await cdu.setSimulatedInt(
        "rtds", c.SimulatedTemps.TT02.value, c.defaultSecondaryReturnTemp
    )
    await cdu.setSimulatedInt(
        "rtds", c.SimulatedTemps.TT31.value, c.defaultSecondarySupplyTemp
    )
    await cdu.setSimulatedInt(
        "rtds", c.SimulatedTemps.TT41.value, c.defaultSecondarySupplyTemp
    )
    await cdu.setSimulatedInt(
        "rtds", c.SimulatedTemps.TT61.value, c.defaultPrimaryReturnTemp
    )
    await cdu.setSimulatedInt(
        "rtds", c.SimulatedTemps.TT62.value, c.defaultPrimaryReturnTemp
    )
    await cdu.setSimulatedInt(
        "rtds", c.SimulatedTemps.TT51.value, c.defaultPrimarySupplyTemp
    )
    await cdu.setSimulatedInt(
        "rtds", c.SimulatedTemps.TT52.value, c.defaultPrimarySupplyTemp
    )

    await cdu.setSimulatedInt(
        "flow", c.SimulatedFlows.FT01.value, c.defaultFlowSecondary
    )
    await cdu.setSimulatedInt("flow", c.SimulatedFlows.FT61.value, c.defaultFlowPrimary)

    await cdu.setSimulatedInt("air", c.SimulatedAir.humidity.value, c.defaultHumidity)
    await cdu.setSimulatedInt("air", c.SimulatedAir.temp.value, c.defaultTemp)

    sleep(1)
    await cdu.setAckAndClearAlarms()
    sleep(1)


@pytest.mark.usefixtures("setup", "setup_redfish")
class Test_Dewpoint:
    # 65F,20%=23F 75F,60%=60.1F
    # LN ( (R/100) * EXP( (18.678-T/234.5) * (T/(257.14+T)  )  )  )
    # (257.14 * G) / (18.678 - G)
    @pytest.mark.parametrize(
        "MT01_humidity_percent, MT01_ambient_temp_F, dewpoint",
        [(20, 65, 23), (60, 75, 60.1)],
    )
    @pytest.mark.asyncio
    async def test_dewpoint_calculation_equation(
        self, MT01_humidity_percent, MT01_ambient_temp_F, dewpoint
    ):
        scalingFactor = 10
        simInputHumidity = MT01_humidity_percent * scalingFactor
        lowLimit = 140
        highLimit = 1400
        m = 1000 / (highLimit - lowLimit)
        scaledTemp = scalingFactor * MT01_ambient_temp_F
        simInputTemp = round((scaledTemp - lowLimit) * m)
        expectedResult = dewpoint * 10

        sleep(2)
        await cdu.setSimulatedInt(
            "air", c.SimulatedAir.humidity.value, simInputHumidity
        )
        await cdu.setSimulatedInt("air", c.SimulatedAir.temp.value, simInputTemp)
        sleep(2)
        actualResult = await cdu.readInt("dewpoint")
        assert actualResult == expectedResult

    @pytest.mark.parametrize(
        "alarmNum, MT01_humidity, MT01_ambient", [(270, -100, 257), (270, 1100, 2000)]
    )
    @pytest.mark.asyncio
    async def test_dewpoint_calculation_alarm_270(
        self, alarmNum, MT01_humidity, MT01_ambient
    ):
        # Arrange
        initAlarmState = await cdu.readAlarm(alarmNum)

        # Act
        await cdu.setSimulatedInt("air", c.SimulatedAir.humidity.value, MT01_humidity)
        await cdu.setSimulatedInt("air", c.SimulatedAir.temp.value, MT01_ambient)

        # Assert
        sleep(3)
        finalAlarmState = await cdu.readAlarm(alarmNum)
        assert (initAlarmState, finalAlarmState) == (False, True)

    @pytest.mark.parametrize(
        "alarmNum, MT01_humidity, MT01_ambient, secondarySupplyTemp",
        [(271, 800, 500, 800), (271, 800, 500, 800)],
    )
    @pytest.mark.asyncio
    async def test_dewpoint_calculation_alarm_271(
        self, alarmNum, MT01_humidity, MT01_ambient, secondarySupplyTemp
    ):
        # Arrange
        initAlarmState = await cdu.readAlarm(alarmNum)

        # Act
        await cdu.setSimulatedInt("air", c.SimulatedAir.humidity.value, MT01_humidity)
        await cdu.setSimulatedInt("air", c.SimulatedAir.temp.value, MT01_ambient)
        await cdu.setSimulatedInt(
            "rtds", c.SimulatedTemps.TT31.value, secondarySupplyTemp
        )
        await cdu.setSimulatedInt(
            "rtds", c.SimulatedTemps.TT41.value, secondarySupplyTemp
        )
        await cdu.setSimulatedInt(
            "rtds", c.SimulatedTemps.TT51.value, secondarySupplyTemp + 200
        )
        await cdu.setSimulatedInt(
            "rtds", c.SimulatedTemps.TT52.value, secondarySupplyTemp + 200
        )
        rf.myRedfish.patch(rf.pathRoot + rf.pathTempSetpoint, {"SetPoint": 10})

        # Assert
        sleep(12)
        finalAlarmState = await cdu.readAlarm(alarmNum)

        # Extra Teardown
        await cdu.setSimulatedInt(
            "air", c.SimulatedAir.humidity.value, c.defaultHumidity
        )
        await cdu.setSimulatedInt("air", c.SimulatedAir.temp.value, c.defaultTemp)
        await cdu.setSimulatedInt(
            "rtds", c.SimulatedTemps.TT31.value, c.defaultSecondarySupplyTemp
        )
        await cdu.setSimulatedInt(
            "rtds", c.SimulatedTemps.TT41.value, c.defaultSecondarySupplyTemp
        )
        rf.myRedfish.patch(rf.pathRoot + rf.pathTempSetpoint, {"SetPoint": 40})
        sleep(12)

        assert (initAlarmState, finalAlarmState) == (False, True)

    @pytest.mark.asyncio
    @pytest.mark.parametrize(
        "alarmNum, MT01_humidity, MT01_ambient, secondarySupplyTemp",
        [(272, 800, 600, 800)],
    )
    async def test_dewpoint_calculation_alarm_272(
        self, alarmNum, MT01_humidity, MT01_ambient, secondarySupplyTemp
    ):
        # Arrange
        initAlarmState = await cdu.readAlarm(alarmNum)
        valveCmd = await cdu.readInt("FCV61")  # divide by 10

        # Act
        await cdu.setSimulatedInt("air", c.SimulatedAir.humidity.value, MT01_humidity)
        await cdu.setSimulatedInt("air", c.SimulatedAir.temp.value, MT01_ambient)
        await cdu.setSimulatedInt(
            "rtds", c.SimulatedTemps.TT31.value, secondarySupplyTemp
        )
        await cdu.setSimulatedInt(
            "rtds", c.SimulatedTemps.TT41.value, secondarySupplyTemp
        )
        await cdu.setSimulatedInt(
            "rtds", c.SimulatedTemps.TT51.value, secondarySupplyTemp + 200
        )
        await cdu.setSimulatedInt(
            "rtds", c.SimulatedTemps.TT52.value, secondarySupplyTemp + 200
        )
        rf.myRedfish.patch(rf.pathRoot + rf.pathTempSetpoint, {"SetPoint": 10})

        # Assert
        sleep(3)
        valveCmd = await cdu.readInt("FCV61")  # divide by 10
        finalAlarmState = await cdu.readAlarm(alarmNum)

        # Extra Teardown, need to set these early for 10 seconds
        await cdu.setSimulatedInt(
            "air", c.SimulatedAir.humidity.value, c.defaultHumidity
        )
        await cdu.setSimulatedInt("air", c.SimulatedAir.temp.value, c.defaultTemp)
        await cdu.setSimulatedInt(
            "rtds", c.SimulatedTemps.TT31.value, c.defaultSecondarySupplyTemp
        )
        await cdu.setSimulatedInt(
            "rtds", c.SimulatedTemps.TT41.value, c.defaultSecondarySupplyTemp
        )
        rf.myRedfish.patch(rf.pathRoot + rf.pathTempSetpoint, {"SetPoint": 40})
        sleep(12)

        assert (initAlarmState, finalAlarmState, valveCmd) == (False, True, 0)

    @pytest.mark.parametrize(
        "alarmNum, MT01_humidity, MT01_ambient, primarySupplyTemp",
        [(273, 400, 500, 600)],
    )
    @pytest.mark.asyncio
    async def test_dewpoint_calculation_alarm_273(
        self, alarmNum, MT01_humidity, MT01_ambient, primarySupplyTemp
    ):
        # Arrange
        initAlarmState = await cdu.readAlarm(alarmNum)

        # Act
        await cdu.setSimulatedInt("air", c.SimulatedAir.humidity.value, MT01_humidity)
        await cdu.setSimulatedInt("air", c.SimulatedAir.temp.value, MT01_ambient)
        await cdu.setSimulatedInt(
            "rtds", c.SimulatedTemps.TT51.value, primarySupplyTemp
        )
        await cdu.setSimulatedInt(
            "rtds", c.SimulatedTemps.TT52.value, primarySupplyTemp
        )

        # Assert
        sleep(3)
        finalAlarmState = await cdu.readAlarm(alarmNum)
        assert (initAlarmState, finalAlarmState) == (False, True)