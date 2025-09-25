import pytest
import pytest_asyncio
from time import sleep
from constants import *
from cdu import *
from opcua_wrapper import *
from redfish_wrapper import *

my_cdu = BaseCDU(OpcuaWrapper(host_ip, opc_port))
myRedfish = RedfishWrapper(login_host, login_account, login_password)

@pytest_asyncio.fixture(scope="session")
async def setup_redfish():
    myRedfish.connect()
    yield
    myRedfish.disconnect()


@pytest_asyncio.fixture(scope="function")
async def setup():
    await my_cdu.set_simulated_int(
        "pressures", SimulatedPressures.PT01.value, defaultSecondarySupplyPressure
    )
    await my_cdu.set_simulated_int(
        "pressures", SimulatedPressures.PT02.value, defaultSecondarySupplyPressure
    )
    await my_cdu.set_simulated_int(
        "pressures", SimulatedPressures.PT32.value, defaultSecondaryReturnPressure
    )
    await my_cdu.set_simulated_int(
        "pressures", SimulatedPressures.PT42.value, defaultSecondaryReturnPressure
    )
    await my_cdu.set_simulated_int(
        "pressures", SimulatedPressures.PT51.value, defaultPrimarySupplyPressure
    )
    await my_cdu.set_simulated_int(
        "pressures", SimulatedPressures.PT52.value, defaultPrimarySupplyPressure
    )
    await my_cdu.set_simulated_int(
        "pressures", SimulatedPressures.PT61.value, defaultPrimaryReturnPressure
    )
    await my_cdu.set_simulated_int(
        "pressures", SimulatedPressures.PT62.value, defaultPrimaryReturnPressure
    )

    await my_cdu.set_simulated_int(
        "rtds", SimulatedTemps.TT01.value, defaultSecondaryReturnTemp
    )
    await my_cdu.set_simulated_int(
        "rtds", SimulatedTemps.TT02.value, defaultSecondaryReturnTemp
    )
    await my_cdu.set_simulated_int(
        "rtds", SimulatedTemps.TT31.value, defaultSecondarySupplyTemp
    )
    await my_cdu.set_simulated_int(
        "rtds", SimulatedTemps.TT41.value, defaultSecondarySupplyTemp
    )
    await my_cdu.set_simulated_int(
        "rtds", SimulatedTemps.TT61.value, defaultPrimaryReturnTemp
    )
    await my_cdu.set_simulated_int(
        "rtds", SimulatedTemps.TT62.value, defaultPrimaryReturnTemp
    )
    await my_cdu.set_simulated_int(
        "rtds", SimulatedTemps.TT51.value, defaultPrimarySupplyTemp
    )
    await my_cdu.set_simulated_int(
        "rtds", SimulatedTemps.TT52.value, defaultPrimarySupplyTemp
    )

    await my_cdu.set_simulated_int("flow", SimulatedFlows.FT01.value, defaultFlowSecondary)
    await my_cdu.set_simulated_int("flow", SimulatedFlows.FT61.value, defaultFlowPrimary)

    await my_cdu.set_simulated_int("air", SimulatedAir.humidity.value, defaultHumidity)
    await my_cdu.set_simulated_int("air", SimulatedAir.temp.value, defaultTemp)

    sleep(1)
    await my_cdu.set_ack_and_clear_alarms()
    sleep(1)

    yield

    await my_cdu.set_simulated_int(
        "pressures", SimulatedPressures.PT01.value, defaultSecondarySupplyPressure
    )
    await my_cdu.set_simulated_int(
        "pressures", SimulatedPressures.PT02.value, defaultSecondarySupplyPressure
    )
    await my_cdu.set_simulated_int(
        "pressures", SimulatedPressures.PT32.value, defaultSecondaryReturnPressure
    )
    await my_cdu.set_simulated_int(
        "pressures", SimulatedPressures.PT42.value, defaultSecondaryReturnPressure
    )
    await my_cdu.set_simulated_int(
        "pressures", SimulatedPressures.PT51.value, defaultPrimarySupplyPressure
    )
    await my_cdu.set_simulated_int(
        "pressures", SimulatedPressures.PT52.value, defaultPrimarySupplyPressure
    )
    await my_cdu.set_simulated_int(
        "pressures", SimulatedPressures.PT61.value, defaultPrimaryReturnPressure
    )
    await my_cdu.set_simulated_int(
        "pressures", SimulatedPressures.PT62.value, defaultPrimaryReturnPressure
    )

    await my_cdu.set_simulated_int(
        "rtds", SimulatedTemps.TT01.value, defaultSecondaryReturnTemp
    )
    await my_cdu.set_simulated_int(
        "rtds", SimulatedTemps.TT02.value, defaultSecondaryReturnTemp
    )
    await my_cdu.set_simulated_int(
        "rtds", SimulatedTemps.TT31.value, defaultSecondarySupplyTemp
    )
    await my_cdu.set_simulated_int(
        "rtds", SimulatedTemps.TT41.value, defaultSecondarySupplyTemp
    )
    await my_cdu.set_simulated_int(
        "rtds", SimulatedTemps.TT61.value, defaultPrimaryReturnTemp
    )
    await my_cdu.set_simulated_int(
        "rtds", SimulatedTemps.TT62.value, defaultPrimaryReturnTemp
    )
    await my_cdu.set_simulated_int(
        "rtds", SimulatedTemps.TT51.value, defaultPrimarySupplyTemp
    )
    await my_cdu.set_simulated_int(
        "rtds", SimulatedTemps.TT52.value, defaultPrimarySupplyTemp
    )

    await my_cdu.set_simulated_int("flow", SimulatedFlows.FT01.value, defaultFlowSecondary)
    await my_cdu.set_simulated_int("flow", SimulatedFlows.FT61.value, defaultFlowPrimary)

    await my_cdu.set_simulated_int("air", SimulatedAir.humidity.value, defaultHumidity)
    await my_cdu.set_simulated_int("air", SimulatedAir.temp.value, defaultTemp)

    sleep(1)
    await my_cdu.set_ack_and_clear_alarms()
    sleep(1)


@pytest.mark.usefixtures("setup", "setup_redfish")
class Test_MTs_and_Dewpoint:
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
        await my_cdu.set_simulated_int(
            "air", SimulatedAir.humidity.value, simInputHumidity
        )
        await my_cdu.set_simulated_int("air", SimulatedAir.temp.value, simInputTemp)
        sleep(2)
        actualResult = await my_cdu.read_int("dewpoint")
        assert actualResult == expectedResult

    @pytest.mark.parametrize(
        "alarmNum, MT01_humidity, MT01_ambient", [(270, -100, 257), (270, 1100, 2000)]
    )
    @pytest.mark.asyncio
    async def test_dewpoint_calculation_alarm_270(
        self, alarmNum, MT01_humidity, MT01_ambient
    ):
        # Arrange
        initAlarmState = await my_cdu.read_alarm(alarmNum)

        # Act
        await my_cdu.set_simulated_int("air", SimulatedAir.humidity.value, MT01_humidity)
        await my_cdu.set_simulated_int("air", SimulatedAir.temp.value, MT01_ambient)

        # Assert
        sleep(3)
        finalAlarmState = await my_cdu.read_alarm(alarmNum)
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
        initAlarmState = await my_cdu.read_alarm(alarmNum)

        # Act
        await my_cdu.set_simulated_int("air", SimulatedAir.humidity.value, MT01_humidity)
        await my_cdu.set_simulated_int("air", SimulatedAir.temp.value, MT01_ambient)
        await my_cdu.set_simulated_int(
            "rtds", SimulatedTemps.TT31.value, secondarySupplyTemp
        )
        await my_cdu.set_simulated_int(
            "rtds", SimulatedTemps.TT41.value, secondarySupplyTemp
        )
        await my_cdu.set_simulated_int(
            "rtds", SimulatedTemps.TT51.value, secondarySupplyTemp + 200
        )
        await my_cdu.set_simulated_int(
            "rtds", SimulatedTemps.TT52.value, secondarySupplyTemp + 200
        )
        myRedfish.patch(pathRoot + pathTempSetpoint, {"SetPoint": 10})

        # Assert
        sleep(12)
        finalAlarmState = await my_cdu.read_alarm(alarmNum)

        # Extra Teardown
        await my_cdu.set_simulated_int("air", SimulatedAir.humidity.value, defaultHumidity)
        await my_cdu.set_simulated_int("air", SimulatedAir.temp.value, defaultTemp)
        await my_cdu.set_simulated_int(
            "rtds", SimulatedTemps.TT31.value, defaultSecondarySupplyTemp
        )
        await my_cdu.set_simulated_int(
            "rtds", SimulatedTemps.TT41.value, defaultSecondarySupplyTemp
        )
        myRedfish.patch(pathRoot + pathTempSetpoint, {"SetPoint": 40})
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
        initAlarmState = await my_cdu.read_alarm(alarmNum)
        valveCmd = await my_cdu.read_int("FCV61")  # divide by 10

        # Act
        await my_cdu.set_simulated_int("air", SimulatedAir.humidity.value, MT01_humidity)
        await my_cdu.set_simulated_int("air", SimulatedAir.temp.value, MT01_ambient)
        await my_cdu.set_simulated_int(
            "rtds", SimulatedTemps.TT31.value, secondarySupplyTemp
        )
        await my_cdu.set_simulated_int(
            "rtds", SimulatedTemps.TT41.value, secondarySupplyTemp
        )
        await my_cdu.set_simulated_int(
            "rtds", SimulatedTemps.TT51.value, secondarySupplyTemp + 200
        )
        await my_cdu.set_simulated_int(
            "rtds", SimulatedTemps.TT52.value, secondarySupplyTemp + 200
        )
        myRedfish.patch(pathRoot + pathTempSetpoint, {"SetPoint": 10})

        # Assert
        sleep(3)
        valveCmd = await my_cdu.read_int("FCV61")  # divide by 10
        finalAlarmState = await my_cdu.read_alarm(alarmNum)

        # Extra Teardown, need to set these early for 10 seconds
        await my_cdu.set_simulated_int("air", SimulatedAir.humidity.value, defaultHumidity)
        await my_cdu.set_simulated_int("air", SimulatedAir.temp.value, defaultTemp)
        await my_cdu.set_simulated_int(
            "rtds", SimulatedTemps.TT31.value, defaultSecondarySupplyTemp
        )
        await my_cdu.set_simulated_int(
            "rtds", SimulatedTemps.TT41.value, defaultSecondarySupplyTemp
        )
        myRedfish.patch(pathRoot + pathTempSetpoint, {"SetPoint": 40})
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
        initAlarmState = await my_cdu.read_alarm(alarmNum)

        # Act
        await my_cdu.set_simulated_int("air", SimulatedAir.humidity.value, MT01_humidity)
        await my_cdu.set_simulated_int("air", SimulatedAir.temp.value, MT01_ambient)
        await my_cdu.set_simulated_int(
            "rtds", SimulatedTemps.TT51.value, primarySupplyTemp
        )
        await my_cdu.set_simulated_int(
            "rtds", SimulatedTemps.TT52.value, primarySupplyTemp
        )

        # Assert
        sleep(3)
        finalAlarmState = await my_cdu.read_alarm(alarmNum)
        assert (initAlarmState, finalAlarmState) == (False, True)