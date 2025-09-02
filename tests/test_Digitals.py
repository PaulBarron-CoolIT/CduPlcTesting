import pytest
import pytest_asyncio
from time import sleep
from cdu import MyCDU
from opcua_wrapper import *
from constants import *

my_cdu = MyCDU(OpcuaWrapper(host_ip, opc_port))


@pytest_asyncio.fixture(scope="function")
async def set_sensors_to_default():
    await my_cdu.set_LT11(True)
    await my_cdu.set_LT12(True)
    await my_cdu.set_LT13(True)
    my_cdu.set_ack_and_clear_alarms()
    sleep(5)
    yield
    await my_cdu.set_LT11(True)
    await my_cdu.set_LT12(True)
    await my_cdu.set_LT13(True) 
    my_cdu.set_ack_and_clear_alarms()       
    return


@pytest.mark.usefixtures("set_sensors_to_default")
class Test_Digitals:
    @pytest.mark.asyncio
    # Warning: Reservoir Level Error
    async def test_set_LT11_false_results_in_alarm_79_active(self):
        # Arrange
        alarmNum = 79
        initVal = await my_cdu.read_LT11()
        initAlarm = await my_cdu.read_alarm(alarmNum)

        # Act
        await my_cdu.set_LT11(False)
        sleep(5)

        # Assert
        finalVal = await my_cdu.read_LT11()
        finalAlarm = await my_cdu.read_alarm(alarmNum)
        assert (initVal, initAlarm, finalVal, finalAlarm) == (True, False, False, True)

    @pytest.mark.asyncio
    # Warning: Reservoir Level Error
    async def test_set_LT11_true_results_in_alarm_79_inActive(self):
        # Arrange
        alarmNum = 79
        await my_cdu.set_LT11(False)
        sleep(5)
        initVal = await my_cdu.read_LT11()
        initAlarm = await my_cdu.read_alarm(alarmNum)

        # Act
        await my_cdu.set_LT11(True)
        sleep(5)

        # Assert
        finalVal = await my_cdu.read_LT11()
        finalAlarm = await my_cdu.read_alarm(alarmNum)
        assert (initVal, initAlarm, finalVal, finalAlarm) == (False, True, True, False)

    @pytest.mark.asyncio
    # 80 Warning: Reservoir Level Low
    async def test_set_LT12_false_results_in_alarm_80_active(self):
        # Arrange
        alarmNum = 80
        initVal = await my_cdu.read_LT12()
        initAlarm = await my_cdu.read_alarm(alarmNum)

        # Act
        await my_cdu.set_LT12(False)
        sleep(5)

        # Assert
        finalVal = await my_cdu.read_LT12()
        finalAlarm = await my_cdu.read_alarm(alarmNum)
        assert (initVal, initAlarm, finalVal, finalAlarm) == (True, False, False, True)

    @pytest.mark.asyncio
    # 80 Warning: Reservoir Level Low
    async def test_set_LT12_true_results_in_alarm_80_inActive(self):
        # Arrange
        alarmNum = 80
        await my_cdu.set_LT12(False)
        sleep(5)
        initVal = await my_cdu.read_LT12()
        initAlarm = await my_cdu.read_alarm(alarmNum)

        # Act
        await my_cdu.set_LT12(True)
        sleep(5)

        # Assert
        finalVal = await my_cdu.read_LT12()
        finalAlarm = await my_cdu.read_alarm(alarmNum)
        assert (initVal, initAlarm, finalVal, finalAlarm) == (False, True, True, False)

    @pytest.mark.asyncio
    # 81 Critical: Reservoir Empty
    async def test_set_LT11_and_LT12_false_results_in_alarm_81_active(self):
        # Arrange
        alarmNum = 81
        initVal1 = await my_cdu.read_LT11()
        initVal2 = await my_cdu.read_LT12()
        initAlarm = await my_cdu.read_alarm(alarmNum)
        sleep(5)

        # Act
        await my_cdu.set_LT11(False)
        await my_cdu.set_LT12(False)
        sleep(5)

        # Assert
        finalVal1 = await my_cdu.read_LT11()
        finalVal2 = await my_cdu.read_LT12()
        finalAlarm = await my_cdu.read_alarm(alarmNum)
        assert (initVal1, initVal2, initAlarm, finalVal1, finalVal2, finalAlarm) == (
            True,
            True,
            False,
            False,
            False,
            True,
        )

    @pytest.mark.asyncio
    # 81 Critical: Reservoir Empty
    async def test_set_LT12_and_LT12_true_results_in_alarm_81_inActive(self):
        # Arrange
        alarmNum = 81
        await my_cdu.set_LT11(False)
        await my_cdu.set_LT12(False)
        sleep(5)
        initVal1 = await my_cdu.read_LT11()
        initVal2 = await my_cdu.read_LT12()
        initAlarm = await my_cdu.read_alarm(alarmNum)

        # Act
        await my_cdu.set_LT11(True)
        await my_cdu.set_LT12(True)
        sleep(5)

        # Assert
        finalVal1 = await my_cdu.read_LT11()
        finalVal2 = await my_cdu.read_LT12()
        finalAlarm = await my_cdu.read_alarm(alarmNum)
        assert (initVal1, initVal2, initAlarm, finalVal1, finalVal2, finalAlarm) == (
            False,
            False,
            True,
            True,
            True,
            False,
        )

    # @pytest.mark.parametrize("input_states, expected_result", [([True, True, False], False), ([True, True, True], False)])
    # async def test_LevelSensors(input_states, expected_result):
    #     await myCDU.setLT11(input_states[0])
    #     await myCDU.setLT12(input_states[1])
    #     await myCDU.setLT13(input_states[2])
    #     sleep(5)
    #     result = await myCDU.readAlarm(79)
    #     assert result == expected_result
