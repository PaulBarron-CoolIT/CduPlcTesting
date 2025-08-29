import pytest
from cdu import CDU
import time
import pytest_asyncio

cdu = CDU()


@pytest_asyncio.fixture(scope="class")
async def expensive_setup():
    await cdu.set_LT11(True)
    await cdu.set_LT12(True)
    await cdu.set_LT13(True)
    return time.sleep(5)


@pytest.mark.usefixtures("expensive_setup")
class Test_Digitals:
    @pytest.mark.asyncio
    # Warning: Reservoir Level Error
    async def test_set_LT11_false_results_in_alarm_79_active(self):
        # Arrange
        alarmNum = 79
        initVal = await cdu.read_LT11()
        initAlarm = await cdu.read_alarm(alarmNum)

        # Act
        await cdu.set_LT11(False)
        time.sleep(3)

        # Assert
        finalVal = await cdu.read_LT11()
        finalAlarm = await cdu.read_alarm(alarmNum)
        assert (initVal, initAlarm, finalVal, finalAlarm) == (True, False, False, True)

    @pytest.mark.asyncio
    # Warning: Reservoir Level Error
    async def test_set_LT11_true_results_in_alarm_79_inActive(self):
        # Arrange
        alarmNum = 79
        await cdu.set_LT11(True)
        time.sleep(3)
        initVal = await cdu.read_LT11()
        initAlarm = await cdu.read_alarm(alarmNum)

        # Act
        await cdu.set_LT11(True)
        time.sleep(3)

        # Assert
        finalVal = await cdu.read_LT11()
        finalAlarm = await cdu.read_alarm(alarmNum)
        assert (initVal, initAlarm, finalVal, finalAlarm) == (True, False, True, False)

    @pytest.mark.asyncio
    # 80 Warning: Reservoir Level Low
    async def test_set_LT12_false_results_in_alarm_80_active(self):
        # Arrange
        alarmNum = 80
        initVal = await cdu.read_LT12()
        initAlarm = await cdu.read_alarm(alarmNum)

        # Act
        await cdu.set_LT12(False)
        time.sleep(3)

        # Assert
        finalVal = await cdu.read_LT12()
        finalAlarm = await cdu.read_alarm(alarmNum)
        assert (initVal, initAlarm, finalVal, finalAlarm) == (True, False, False, True)

    @pytest.mark.asyncio
    # 80 Warning: Reservoir Level Low
    async def test_set_LT12_true_results_in_alarm_80_inActive(self):
        # Arrange
        alarmNum = 80
        await cdu.set_LT12(True)
        time.sleep(3)
        initVal = await cdu.read_LT12()
        initAlarm = await cdu.read_alarm(alarmNum)

        # Act
        await cdu.set_LT12(True)
        time.sleep(3)

        # Assert
        finalVal = await cdu.read_LT12()
        finalAlarm = await cdu.read_alarm(alarmNum)
        assert (initVal, initAlarm, finalVal, finalAlarm) == (True, False, True, False)

    @pytest.mark.asyncio
    # 81 Critical: Reservoir Empty
    async def test_set_LT11_and_LT12_false_results_in_alarm_81_active(self):
        # Arrange
        alarmNum = 81
        initVal1 = await cdu.read_LT11()
        initVal2 = await cdu.read_LT12()
        initAlarm = await cdu.read_alarm(alarmNum)

        # Act
        await cdu.set_LT11(False)
        await cdu.set_LT12(False)
        time.sleep(3)

        # Assert
        finalVal1 = await cdu.read_LT11()
        finalVal2 = await cdu.read_LT12()
        finalAlarm = await cdu.read_alarm(alarmNum)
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
        initVal1 = await cdu.read_LT11()
        initVal2 = await cdu.read_LT12()
        initAlarm = await cdu.read_alarm(alarmNum)

        # Act
        await cdu.set_LT11(True)
        await cdu.set_LT12(True)
        time.sleep(3)

        # Assert
        finalVal1 = await cdu.read_LT11()
        finalVal2 = await cdu.read_LT12()
        finalAlarm = await cdu.read_alarm(alarmNum)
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
    #     time.sleep(3)
    #     result = await myCDU.readAlarm(79)
    #     assert result == expected_result
