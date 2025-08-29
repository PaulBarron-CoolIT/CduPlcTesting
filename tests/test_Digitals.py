import pytest
from cdu import CDU
import time
import pytest_asyncio

cdu = CDU()


@pytest_asyncio.fixture(scope="class")
async def expensive_setup():
    await cdu.setLT11(True)
    await cdu.setLT12(True)
    await cdu.setLT13(True)
    return time.sleep(5)


@pytest.mark.usefixtures("expensive_setup")
class Test_Digitals:
    @pytest.mark.asyncio
    # Warning: Reservoir Level Error
    async def test_set_LT11_false_results_in_alarm_79_active(self):
        # Arrange
        alarmNum = 79
        initVal = await cdu.readLT11()
        initAlarm = await cdu.readAlarm(alarmNum)

        # Act
        await cdu.setLT11(False)
        time.sleep(3)

        # Assert
        finalVal = await cdu.readLT11()
        finalAlarm = await cdu.readAlarm(alarmNum)
        assert (initVal, initAlarm, finalVal, finalAlarm) == (True, False, False, True)

    @pytest.mark.asyncio
    # Warning: Reservoir Level Error
    async def test_set_LT11_true_results_in_alarm_79_inActive(self):
        # Arrange
        alarmNum = 79
        await cdu.setLT11(True)
        time.sleep(3)
        initVal = await cdu.readLT11()
        initAlarm = await cdu.readAlarm(alarmNum)

        # Act
        await cdu.setLT11(True)
        time.sleep(3)

        # Assert
        finalVal = await cdu.readLT11()
        finalAlarm = await cdu.readAlarm(alarmNum)
        assert (initVal, initAlarm, finalVal, finalAlarm) == (True, False, True, False)

    @pytest.mark.asyncio
    # 80 Warning: Reservoir Level Low
    async def test_set_LT12_false_results_in_alarm_80_active(self):
        # Arrange
        alarmNum = 80
        initVal = await cdu.readLT12()
        initAlarm = await cdu.readAlarm(alarmNum)

        # Act
        await cdu.setLT12(False)
        time.sleep(3)

        # Assert
        finalVal = await cdu.readLT12()
        finalAlarm = await cdu.readAlarm(alarmNum)
        assert (initVal, initAlarm, finalVal, finalAlarm) == (True, False, False, True)

    @pytest.mark.asyncio
    # 80 Warning: Reservoir Level Low
    async def test_set_LT12_true_results_in_alarm_80_inActive(self):
        # Arrange
        alarmNum = 80
        await cdu.setLT12(True)
        time.sleep(3)
        initVal = await cdu.readLT12()
        initAlarm = await cdu.readAlarm(alarmNum)

        # Act
        await cdu.setLT12(True)
        time.sleep(3)

        # Assert
        finalVal = await cdu.readLT12()
        finalAlarm = await cdu.readAlarm(alarmNum)
        assert (initVal, initAlarm, finalVal, finalAlarm) == (True, False, True, False)

    @pytest.mark.asyncio
    # 81 Critical: Reservoir Empty
    async def test_set_LT11_and_LT12_false_results_in_alarm_81_active(self):
        # Arrange
        alarmNum = 81
        initVal1 = await cdu.readLT11()
        initVal2 = await cdu.readLT12()
        initAlarm = await cdu.readAlarm(alarmNum)

        # Act
        await cdu.setLT11(False)
        await cdu.setLT12(False)
        time.sleep(3)

        # Assert
        finalVal1 = await cdu.readLT11()
        finalVal2 = await cdu.readLT12()
        finalAlarm = await cdu.readAlarm(alarmNum)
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
        initVal1 = await cdu.readLT11()
        initVal2 = await cdu.readLT12()
        initAlarm = await cdu.readAlarm(alarmNum)

        # Act
        await cdu.setLT11(True)
        await cdu.setLT12(True)
        time.sleep(3)

        # Assert
        finalVal1 = await cdu.readLT11()
        finalVal2 = await cdu.readLT12()
        finalAlarm = await cdu.readAlarm(alarmNum)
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
