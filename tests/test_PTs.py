import pytest
from cdu import CDU
from time import sleep
from constants import SimulatedPressures

cdu = CDU()


class Test_PTs:
    @pytest.mark.parametrize(
        "scaledOutput, simulatedValue, scaledHmiValue",
        [("scaledHmiPT01", 4000, 0), ("scaledHmiPT01", 20000, 1450)],
    )
    @pytest.mark.asyncio
    async def test_set_PT(self, scaledOutput, simulatedValue, scaledHmiValue):
        await cdu.set_simulated_int(
            "pressures", SimulatedPressures.PT01.value, simulatedValue
        )
        sleep(3)
        readVal = await cdu.read_int(scaledOutput)
        assert readVal == scaledHmiValue

    @pytest.mark.asyncio
    async def test_alarm_47(self):
        await cdu.set_simulated_int("pressures", SimulatedPressures.PT01.value, 6000)
        await cdu.set_ack_and_clear_alarms()
        sleep(3)

        initResp = await cdu.read_alarm(47)
        await cdu.set_simulated_int("pressures", SimulatedPressures.PT01.value, 21000)

        sleep(3)
        finalResp = await cdu.read_alarm(47)
        assert (initResp, finalResp) == (False, True)
