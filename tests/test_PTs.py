import pytest
from time import sleep
from cdu import MyCDU
from constants import *
from opcua_wrapper import *

my_cdu = MyCDU(OpcuaWrapper(host_ip, opc_port))


class Test_PTs:
    @pytest.mark.parametrize(
        "scaledOutput, simulatedValue, scaledHmiValue",
        [("scaledHmiPT01", 4000, 0), ("scaledHmiPT01", 20000, 1450)],
    )
    @pytest.mark.asyncio
    async def test_set_PT(self, scaledOutput, simulatedValue, scaledHmiValue):
        await my_cdu.set_simulated_int(
            "pressures", SimulatedPressures.PT01.value, simulatedValue
        )
        sleep(3)
        readVal = await my_cdu.read_int(scaledOutput)
        assert readVal == scaledHmiValue

    @pytest.mark.asyncio
    async def test_alarm_47(self):
        await my_cdu.set_simulated_int("pressures", SimulatedPressures.PT01.value, 6000)
        await my_cdu.set_ack_and_clear_alarms()
        sleep(3)

        initResp = await my_cdu.read_alarm(47)
        await my_cdu.set_simulated_int("pressures", SimulatedPressures.PT01.value, 21000)

        sleep(3)
        finalResp = await my_cdu.read_alarm(47)
        assert (initResp, finalResp) == (False, True)
