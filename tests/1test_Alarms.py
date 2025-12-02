import pytest
import pytest_asyncio
from time import sleep
from constants import *
from cdu import *
from opcua_wrapper import *

my_cdu = BaseCDU(OpcuaWrapper(host_ip, opc_port))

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


@pytest.mark.usefixtures("setup")
class Test_Alarms:
    @pytest.mark.parametrize(
        "alarmNum, supplyPressureMilliamps, returnPressureMilliamps",
        [(51, 8500, 4500), (52, 8500, 4100), (53, 8500, 3500), (53, 20000, 4500)],
    )
    @pytest.mark.asyncio
    async def test_increase_secondary_differential_pressure_results_in_alarm_51_52_53(
        self, alarmNum, supplyPressureMilliamps, returnPressureMilliamps
    ):
        # Arrange
        await my_cdu.set_simulated_int(
            "pressures", SimulatedPressures.PT32.value, defaultSecondarySupplyPressure
        )
        await my_cdu.set_simulated_int(
            "pressures", SimulatedPressures.PT42.value, defaultSecondarySupplyPressure
        )
        await my_cdu.set_simulated_int(
            "pressures", SimulatedPressures.PT01.value, defaultSecondaryReturnPressure
        )
        await my_cdu.set_simulated_int(
            "pressures", SimulatedPressures.PT02.value, defaultSecondaryReturnPressure
        )
        await my_cdu.set_ack_and_clear_alarms()
        sleep(3)
        initAlarmState = await my_cdu.read_alarm(alarmNum)

        # Act
        await my_cdu.set_simulated_int(
            "pressures", SimulatedPressures.PT32.value, supplyPressureMilliamps
        )
        await my_cdu.set_simulated_int(
            "pressures", SimulatedPressures.PT42.value, supplyPressureMilliamps
        )
        await my_cdu.set_simulated_int(
            "pressures", SimulatedPressures.PT01.value, returnPressureMilliamps
        )
        await my_cdu.set_simulated_int(
            "pressures", SimulatedPressures.PT02.value, returnPressureMilliamps
        )

        # Assert
        sleep(3)
        finalAlarmState = await my_cdu.read_alarm(alarmNum)
        assert (initAlarmState, finalAlarmState) == (False, True)
# Todo: Need to add a check that the CDU is on, not off otherwise some tests fail

    @pytest.mark.parametrize(
        "alarmNum, supplyPressureMilliamps, returnPressureMilliamps",
        [(216, 8500, 4500), (217, 8600, 4100), (215, 8500, 3500), (215, 20000, 4500)],
    )
    @pytest.mark.asyncio
    async def test_increase_primary_differential_pressure_results_in_alarm_215_216_217(
        self, alarmNum, supplyPressureMilliamps, returnPressureMilliamps
    ):
        # Arrange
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
        await my_cdu.set_ack_and_clear_alarms()
        sleep(3)
        initAlarmState = await my_cdu.read_alarm(alarmNum)
        
        # Act
        await my_cdu.set_simulated_int(
            "pressures", SimulatedPressures.PT51.value, supplyPressureMilliamps
        )
        await my_cdu.set_simulated_int(
            "pressures", SimulatedPressures.PT52.value, supplyPressureMilliamps
        )
        await my_cdu.set_simulated_int(
            "pressures", SimulatedPressures.PT61.value, returnPressureMilliamps
        )
        await my_cdu.set_simulated_int(
            "pressures", SimulatedPressures.PT62.value, returnPressureMilliamps
        )

        # Assert
        sleep(3)
        finalAlarmState = await my_cdu.read_alarm(alarmNum)
        assert (initAlarmState, finalAlarmState) == (False, True)
# Todo: Need to add a check that the CDU is on, not off otherwise some tests fail

    @pytest.mark.parametrize("alarmNum, temp", [(235, 1500)])
    @pytest.mark.asyncio
    async def test_increase_primary_supply_temp_results_in_alarm_235(
        self, alarmNum, temp
    ):
        # Arrange
        await my_cdu.set_simulated_int(
            "rtds", SimulatedTemps.TT51.value, defaultPrimarySupplyTemp
        )
        await my_cdu.set_simulated_int(
            "rtds", SimulatedTemps.TT52.value, defaultPrimarySupplyTemp
        )

        await my_cdu.set_ack_and_clear_alarms()
        sleep(3)

        # Act
        initAlarmState = await my_cdu.read_alarm(alarmNum)
        await my_cdu.set_simulated_int("rtds", SimulatedTemps.TT51.value, temp)
        await my_cdu.set_simulated_int("rtds", SimulatedTemps.TT52.value, temp)

        # Assert
        sleep(5)
        finalAlarmState = await my_cdu.read_alarm(alarmNum)
        # Add check for valve going to Max Open mode
        assert (initAlarmState, finalAlarmState) == (False, True)

    @pytest.mark.parametrize("alarmNum, temp", [(245, 1700)])
    @pytest.mark.asyncio
    async def test_increase_primary_return_temp_results_in_alarm_245(
        self, alarmNum, temp
    ):
        # Arrange
        await my_cdu.set_simulated_int(
            "rtds", SimulatedTemps.TT61.value, defaultPrimarySupplyTemp
        )
        await my_cdu.set_simulated_int(
            "rtds", SimulatedTemps.TT62.value, defaultPrimarySupplyTemp
        )

        await my_cdu.set_ack_and_clear_alarms()
        sleep(3)

        # Act
        initAlarmState = await my_cdu.read_alarm(alarmNum)
        await my_cdu.set_simulated_int("rtds", SimulatedTemps.TT61.value, temp)
        await my_cdu.set_simulated_int("rtds", SimulatedTemps.TT62.value, temp)

        # Assert
        sleep(5)
        finalAlarmState = await my_cdu.read_alarm(alarmNum)
        # Add check for valve going to Max Open mode
        assert (initAlarmState, finalAlarmState) == (False, True)

    @pytest.mark.parametrize("alarmNum, temp", [(32, 1700)])
    @pytest.mark.asyncio
    async def test_increase_secondary_return_temp_results_in_alarm_32(
        self, alarmNum, temp
    ):
        # Arrange
        await my_cdu.set_simulated_int(
            "rtds", SimulatedTemps.TT01.value, defaultPrimarySupplyTemp
        )
        await my_cdu.set_simulated_int(
            "rtds", SimulatedTemps.TT02.value, defaultPrimarySupplyTemp
        )

        await my_cdu.set_ack_and_clear_alarms()
        sleep(3)

        # Act
        initAlarmState = await my_cdu.read_alarm(alarmNum)
        await my_cdu.set_simulated_int("rtds", SimulatedTemps.TT01.value, temp)
        await my_cdu.set_simulated_int("rtds", SimulatedTemps.TT02.value, temp)

        # Assert
        sleep(5)
        finalAlarmState = await my_cdu.read_alarm(alarmNum)
        # Add check for valve going to Max Open mode
        assert (initAlarmState, finalAlarmState) == (False, True)

    @pytest.mark.parametrize("alarmNum, temp", [(22, 1700)])
    @pytest.mark.asyncio
    async def test_increase_secondary_supply_temp_results_in_alarm_22(
        self, alarmNum, temp
    ):
        # Arrange
        await my_cdu.set_simulated_int(
            "rtds", SimulatedTemps.TT31.value, defaultPrimarySupplyTemp
        )
        await my_cdu.set_simulated_int(
            "rtds", SimulatedTemps.TT41.value, defaultPrimarySupplyTemp
        )

        await my_cdu.set_ack_and_clear_alarms()
        sleep(3)

        # Act
        initAlarmState = await my_cdu.read_alarm(alarmNum)
        await my_cdu.set_simulated_int("rtds", SimulatedTemps.TT31.value, temp)
        await my_cdu.set_simulated_int("rtds", SimulatedTemps.TT41.value, temp)

        # Assert
        sleep(5)
        finalAlarmState = await my_cdu.read_alarm(alarmNum)
        # Add check for valve going to Max Open mode
        assert (initAlarmState, finalAlarmState) == (False, True)

    # (1500, 10, 1015), (2300, 10, 1556)
    @pytest.mark.parametrize(
        "flow, secondaryReturnTemp, result", [(1444, 1200, 10152), (2000, 1200, 15559)]
    )
    @pytest.mark.asyncio
    async def test_cooling_capacity(self, flow, secondaryReturnTemp, result):
        await my_cdu.set_simulated_int(
            "rtds", SimulatedTemps.TT01.value, secondaryReturnTemp
        )
        await my_cdu.set_simulated_int(
            "rtds", SimulatedTemps.TT02.value, secondaryReturnTemp
        )
        await my_cdu.set_simulated_int(
            "rtds", SimulatedTemps.TT31.value, defaultSecondarySupplyTemp
        )
        await my_cdu.set_simulated_int(
            "rtds", SimulatedTemps.TT41.value, defaultSecondarySupplyTemp
        )
        await my_cdu.set_simulated_int("flow", SimulatedFlows.FT01.value, flow)

        # Assert
        sleep(3)
        coolingCapacity = await my_cdu.read_int("coolingCapacity")
        print(coolingCapacity)
        assert coolingCapacity == result
