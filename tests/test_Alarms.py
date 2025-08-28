import pytest
import pytest_asyncio
import CDU
from time import sleep
from enum import Enum
from constants import SimulatedPressures
from constants import SimulatedTemps
from constants import SimulatedFlows
from constants import SimulatedAir

cdu = CDU.CDU_General()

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

@pytest_asyncio.fixture(scope="class")
async def setup():
    await cdu.setSimulatedInt("pressures", SimulatedPressures.PT01.value, defaultSecondarySupplyPressure)
    await cdu.setSimulatedInt("pressures", SimulatedPressures.PT02.value, defaultSecondarySupplyPressure)
    await cdu.setSimulatedInt("pressures", SimulatedPressures.PT32.value, defaultSecondaryReturnPressure)
    await cdu.setSimulatedInt("pressures", SimulatedPressures.PT42.value, defaultSecondaryReturnPressure)
    await cdu.setSimulatedInt("pressures", SimulatedPressures.PT51.value, defaultPrimarySupplyPressure)
    await cdu.setSimulatedInt("pressures", SimulatedPressures.PT52.value, defaultPrimarySupplyPressure)
    await cdu.setSimulatedInt("pressures", SimulatedPressures.PT61.value, defaultPrimaryReturnPressure)
    await cdu.setSimulatedInt("pressures", SimulatedPressures.PT62.value, defaultPrimaryReturnPressure)

    await cdu.setSimulatedInt("rtds", SimulatedTemps.TT01.value, defaultSecondaryReturnTemp)
    await cdu.setSimulatedInt("rtds", SimulatedTemps.TT02.value, defaultSecondaryReturnTemp)
    await cdu.setSimulatedInt("rtds", SimulatedTemps.TT31.value, defaultSecondarySupplyTemp)
    await cdu.setSimulatedInt("rtds", SimulatedTemps.TT41.value, defaultSecondarySupplyTemp)
    await cdu.setSimulatedInt("rtds", SimulatedTemps.TT61.value, defaultPrimaryReturnTemp)
    await cdu.setSimulatedInt("rtds", SimulatedTemps.TT62.value, defaultPrimaryReturnTemp)
    await cdu.setSimulatedInt("rtds", SimulatedTemps.TT51.value, defaultPrimarySupplyTemp)
    await cdu.setSimulatedInt("rtds", SimulatedTemps.TT52.value, defaultPrimarySupplyTemp)

    await cdu.setSimulatedInt("flow", SimulatedFlows.FT01.value, defaultFlowSecondary)
    await cdu.setSimulatedInt("flow", SimulatedFlows.FT61.value, defaultFlowPrimary)

    await cdu.setSimulatedInt("air", SimulatedAir.humidity.value, defaultHumidity)
    await cdu.setSimulatedInt("air", SimulatedAir.temp.value, defaultTemp)

    sleep(1)
    await cdu.setAckAndClearAlarms()
    sleep(1)

    yield

    await cdu.setSimulatedInt("pressures", SimulatedPressures.PT01.value, defaultSecondarySupplyPressure)
    await cdu.setSimulatedInt("pressures", SimulatedPressures.PT02.value, defaultSecondarySupplyPressure)
    await cdu.setSimulatedInt("pressures", SimulatedPressures.PT32.value, defaultSecondaryReturnPressure)
    await cdu.setSimulatedInt("pressures", SimulatedPressures.PT42.value, defaultSecondaryReturnPressure)
    await cdu.setSimulatedInt("pressures", SimulatedPressures.PT51.value, defaultPrimarySupplyPressure)
    await cdu.setSimulatedInt("pressures", SimulatedPressures.PT52.value, defaultPrimarySupplyPressure)
    await cdu.setSimulatedInt("pressures", SimulatedPressures.PT61.value, defaultPrimaryReturnPressure)
    await cdu.setSimulatedInt("pressures", SimulatedPressures.PT62.value, defaultPrimaryReturnPressure)

    await cdu.setSimulatedInt("rtds", SimulatedTemps.TT01.value, defaultSecondaryReturnTemp)
    await cdu.setSimulatedInt("rtds", SimulatedTemps.TT02.value, defaultSecondaryReturnTemp)
    await cdu.setSimulatedInt("rtds", SimulatedTemps.TT31.value, defaultSecondarySupplyTemp)
    await cdu.setSimulatedInt("rtds", SimulatedTemps.TT41.value, defaultSecondarySupplyTemp)
    await cdu.setSimulatedInt("rtds", SimulatedTemps.TT61.value, defaultPrimaryReturnTemp)
    await cdu.setSimulatedInt("rtds", SimulatedTemps.TT62.value, defaultPrimaryReturnTemp)
    await cdu.setSimulatedInt("rtds", SimulatedTemps.TT51.value, defaultPrimarySupplyTemp)
    await cdu.setSimulatedInt("rtds", SimulatedTemps.TT52.value, defaultPrimarySupplyTemp)

    await cdu.setSimulatedInt("flow", SimulatedFlows.FT01.value, defaultFlowSecondary)
    await cdu.setSimulatedInt("flow", SimulatedFlows.FT61.value, defaultFlowPrimary)

    await cdu.setSimulatedInt("air", SimulatedAir.humidity.value, defaultHumidity)
    await cdu.setSimulatedInt("air", SimulatedAir.temp.value, defaultTemp)

    sleep(2)
    await cdu.setAckAndClearAlarms()


@pytest.mark.usefixtures("setup")
class Test_Alarms:
    @pytest.mark.parametrize("alarmNum, supplyPressureMilliamps, returnPressureMilliamps", [(51, 8500, 4500), (52, 8500, 4100), (53, 8500, 3500), (53, 20000, 4500)])
    @pytest.mark.asyncio
    async def test_increase_secondary_differential_pressure_results_in_alarms(self, alarmNum, supplyPressureMilliamps, returnPressureMilliamps):
        # Arrange
        await cdu.setSimulatedInt("pressures", SimulatedPressures.PT32.value, defaultSecondarySupplyPressure)
        await cdu.setSimulatedInt("pressures", SimulatedPressures.PT42.value, defaultSecondarySupplyPressure)
        await cdu.setSimulatedInt("pressures", SimulatedPressures.PT01.value, defaultSecondaryReturnPressure)
        await cdu.setSimulatedInt("pressures", SimulatedPressures.PT02.value, defaultSecondaryReturnPressure)
        await cdu.setAckAndClearAlarms()
        sleep(3)

        # Act
        initAlarmState = await cdu.readAlarm(alarmNum)
        await cdu.setSimulatedInt("pressures", SimulatedPressures.PT32.value, supplyPressureMilliamps)
        await cdu.setSimulatedInt("pressures", SimulatedPressures.PT42.value, supplyPressureMilliamps)
        await cdu.setSimulatedInt("pressures", SimulatedPressures.PT01.value, returnPressureMilliamps)
        await cdu.setSimulatedInt("pressures", SimulatedPressures.PT02.value, returnPressureMilliamps)

        # Assert
        sleep(3)
        finalAlarmState = await cdu.readAlarm(alarmNum)
        assert (initAlarmState, finalAlarmState) == (False, True)


    @pytest.mark.parametrize("alarmNum, supplyPressureMilliamps, returnPressureMilliamps", [(216, 8500, 4500), (217, 8600, 4100), (215, 8500, 3500), (215, 20000, 4500)])
    @pytest.mark.asyncio
    async def test_increase_primary_differential_pressure_results_in_alarms(self, alarmNum, supplyPressureMilliamps, returnPressureMilliamps):
        # Arrange
        await cdu.setSimulatedInt("pressures", SimulatedPressures.PT51.value, defaultPrimarySupplyPressure)
        await cdu.setSimulatedInt("pressures", SimulatedPressures.PT52.value, defaultPrimarySupplyPressure)
        await cdu.setSimulatedInt("pressures", SimulatedPressures.PT61.value, defaultPrimaryReturnPressure)
        await cdu.setSimulatedInt("pressures", SimulatedPressures.PT62.value, defaultPrimaryReturnPressure)
        await cdu.setAckAndClearAlarms()
        sleep(3)

        # Act
        initAlarmState = await cdu.readAlarm(alarmNum)
        await cdu.setSimulatedInt("pressures", SimulatedPressures.PT51.value, supplyPressureMilliamps)
        await cdu.setSimulatedInt("pressures", SimulatedPressures.PT52.value, supplyPressureMilliamps)
        await cdu.setSimulatedInt("pressures", SimulatedPressures.PT61.value, returnPressureMilliamps)
        await cdu.setSimulatedInt("pressures", SimulatedPressures.PT62.value, returnPressureMilliamps)

        # Assert
        sleep(3)
        finalAlarmState = await cdu.readAlarm(alarmNum)
        assert (initAlarmState, finalAlarmState) == (False, True)


    @pytest.mark.parametrize("alarmNum, temp", [(235, 1500)])
    @pytest.mark.asyncio
    async def test_increase_primary_supply_temp_results_in_alarm_235(self, alarmNum, temp):
        # Arrange
        await cdu.setSimulatedInt("rtds", SimulatedTemps.TT51.value, defaultPrimarySupplyTemp)
        await cdu.setSimulatedInt("rtds", SimulatedTemps.TT52.value, defaultPrimarySupplyTemp)

        await cdu.setAckAndClearAlarms()
        sleep(3)

        # Act
        initAlarmState = await cdu.readAlarm(alarmNum)
        await cdu.setSimulatedInt("rtds", SimulatedTemps.TT51.value, temp)
        await cdu.setSimulatedInt("rtds", SimulatedTemps.TT52.value, temp)

        # Assert
        sleep(5)
        finalAlarmState = await cdu.readAlarm(alarmNum)
        # Add check for valve going to Max Open mode
        assert (initAlarmState, finalAlarmState) == (False, True)


    @pytest.mark.parametrize("alarmNum, temp", [(245, 1700)])
    @pytest.mark.asyncio
    async def test_increase_primary_return_temp_results_in_alarm_245(self, alarmNum, temp):
        # Arrange
        await cdu.setSimulatedInt("rtds", SimulatedTemps.TT61.value, defaultPrimarySupplyTemp)
        await cdu.setSimulatedInt("rtds", SimulatedTemps.TT62.value, defaultPrimarySupplyTemp)

        await cdu.setAckAndClearAlarms()
        sleep(3)

        # Act
        initAlarmState = await cdu.readAlarm(alarmNum)
        await cdu.setSimulatedInt("rtds", SimulatedTemps.TT61.value, temp)
        await cdu.setSimulatedInt("rtds", SimulatedTemps.TT62.value, temp)

        # Assert
        sleep(5)
        finalAlarmState = await cdu.readAlarm(alarmNum)
        # Add check for valve going to Max Open mode
        assert (initAlarmState, finalAlarmState) == (False, True)


    @pytest.mark.parametrize("alarmNum, temp", [(32, 1700)])
    @pytest.mark.asyncio
    async def test_increase_secondary_return_temp_results_in_alarm_32(self, alarmNum, temp):
        # Arrange
        await cdu.setSimulatedInt("rtds", SimulatedTemps.TT01.value, defaultPrimarySupplyTemp)
        await cdu.setSimulatedInt("rtds", SimulatedTemps.TT02.value, defaultPrimarySupplyTemp)

        await cdu.setAckAndClearAlarms()
        sleep(3)

        # Act
        initAlarmState = await cdu.readAlarm(alarmNum)
        await cdu.setSimulatedInt("rtds", SimulatedTemps.TT01.value, temp)
        await cdu.setSimulatedInt("rtds", SimulatedTemps.TT02.value, temp)

        # Assert
        sleep(5)
        finalAlarmState = await cdu.readAlarm(alarmNum)
        # Add check for valve going to Max Open mode
        assert (initAlarmState, finalAlarmState) == (False, True)


    @pytest.mark.parametrize("alarmNum, temp", [(22, 1700)])
    @pytest.mark.asyncio
    async def test_increase_secondary_supply_temp_results_in_alarm_22(self, alarmNum, temp):
        # Arrange
        await cdu.setSimulatedInt("rtds", SimulatedTemps.TT31.value, defaultPrimarySupplyTemp)
        await cdu.setSimulatedInt("rtds", SimulatedTemps.TT41.value, defaultPrimarySupplyTemp)

        await cdu.setAckAndClearAlarms()
        sleep(3)

        # Act
        initAlarmState = await cdu.readAlarm(alarmNum)
        await cdu.setSimulatedInt("rtds", SimulatedTemps.TT31.value, temp)
        await cdu.setSimulatedInt("rtds", SimulatedTemps.TT41.value, temp)

        # Assert
        sleep(5)
        finalAlarmState = await cdu.readAlarm(alarmNum)
        # Add check for valve going to Max Open mode
        assert (initAlarmState, finalAlarmState) == (False, True)


    # (1500, 10, 1015), (2300, 10, 1556)
    @pytest.mark.parametrize("flow, secondaryReturnTemp, result", [(1444, 1200, 10152), (2000, 1200, 15559)])
    @pytest.mark.asyncio
    async def test_cooling_capacity(self, flow, secondaryReturnTemp, result):
        await cdu.setSimulatedInt("rtds", SimulatedTemps.TT01.value, secondaryReturnTemp)
        await cdu.setSimulatedInt("rtds", SimulatedTemps.TT02.value, secondaryReturnTemp)
        await cdu.setSimulatedInt("rtds", SimulatedTemps.TT31.value, defaultSecondarySupplyTemp)
        await cdu.setSimulatedInt("rtds", SimulatedTemps.TT41.value, defaultSecondarySupplyTemp)
        await cdu.setSimulatedInt("flow", SimulatedFlows.FT01.value, flow)

        # Assert
        sleep(3)
        coolingCapacity = await cdu.readInt("coolingCapacity")
        print(coolingCapacity)
        assert coolingCapacity == result


    @pytest.mark.parametrize("MT01_humidity, MT01_ambient, dewpoint", [(200, 430, 257), (600, 500, 619)])
    @pytest.mark.asyncio
    async def test_dewpoint_calculation_equation(self, MT01_humidity, MT01_ambient, dewpoint):
        await cdu.setSimulatedInt("air", SimulatedAir.humidity.value, MT01_humidity)
        await cdu.setSimulatedInt("air", SimulatedAir.temp.value, MT01_ambient)    
        result = await cdu.readInt("dewpoint")
        assert result == dewpoint


    @pytest.mark.parametrize("alarmNum, MT01_humidity, MT01_ambient", [(270, -100, 257), (270, 1100, 2000)])
    @pytest.mark.asyncio
    async def test_dewpoint_calculation_alarm_270(self, alarmNum, MT01_humidity, MT01_ambient):
        # Arrange
        await cdu.setSimulatedInt("air", SimulatedAir.humidity.value, defaultHumidity)
        await cdu.setSimulatedInt("air", SimulatedAir.temp.value, defaultTemp)  

        await cdu.setAckAndClearAlarms()
        sleep(3)

        # Act
        initAlarmState = await cdu.readAlarm(alarmNum)
        await cdu.setSimulatedInt("air", SimulatedAir.humidity.value, MT01_humidity)
        await cdu.setSimulatedInt("air", SimulatedAir.temp.value, MT01_ambient)  

        # Assert
        sleep(3)
        finalAlarmState = await cdu.readAlarm(alarmNum)
        assert (initAlarmState, finalAlarmState) == (False, True)


    @pytest.mark.parametrize("alarmNum, MT01_humidity, MT01_ambient, supplyTemp", [(271, 400, 500, 600), 
                                                                                   (272, 600, 500, 500)])
    @pytest.mark.asyncio
    async def test_dewpoint_calculation_alarm_271_272(self, alarmNum, MT01_humidity, MT01_ambient, supplyTemp):
        # Arrange
        initAlarmState = await cdu.readAlarm(alarmNum)

        # Act
        await cdu.setSimulatedInt("air", SimulatedAir.humidity.value, MT01_humidity)
        await cdu.setSimulatedInt("air", SimulatedAir.temp.value, MT01_ambient)
        await cdu.setSimulatedInt("rtds", SimulatedTemps.TT31.value, supplyTemp)
        await cdu.setSimulatedInt("rtds", SimulatedTemps.TT41.value, supplyTemp)   
        await cdu.setSimulatedInt("rtds", SimulatedTemps.TT51.value, 700)
        await cdu.setSimulatedInt("rtds", SimulatedTemps.TT61.value, 700)     

        # Assert
        sleep(15)
        finalAlarmState = await cdu.readAlarm(alarmNum)
        assert (initAlarmState, finalAlarmState) == (False, True)


    @pytest.mark.parametrize("alarmNum, MT01_humidity, MT01_ambient, supplyTemp", [(273, 400, 500, 600)])
    @pytest.mark.asyncio
    async def test_dewpoint_calculation_alarm_273(self, alarmNum, MT01_humidity, MT01_ambient, supplyTemp):
        # Arrange
        initAlarmState = await cdu.readAlarm(alarmNum)

        # Act
        await cdu.setSimulatedInt("air", SimulatedAir.humidity.value, MT01_humidity)
        await cdu.setSimulatedInt("air", SimulatedAir.temp.value, MT01_ambient)
        await cdu.setSimulatedInt("rtds", SimulatedTemps.TT51.value, supplyTemp)
        await cdu.setSimulatedInt("rtds", SimulatedTemps.TT52.value, supplyTemp)       

        # Assert
        sleep(3)
        finalAlarmState = await cdu.readAlarm(alarmNum)
        assert (initAlarmState, finalAlarmState) == (False, True)