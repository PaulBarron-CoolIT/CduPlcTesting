import pytest
from time import sleep
from cdu import BaseCDU
from constants import *
from opcua_wrapper import *

my_cdu = BaseCDU(OpcuaCduInterface(host_ip, opc_port))


class Test_PTs:
    # @pytest.mark.parametrize("sensor, simulatedValue, scaledHmiValue", [("PT01", 4000, 0), ("PT01", 20000, 1450)])
    @pytest.mark.parametrize(
        "sensor, simulatedValue, scaledHmiValue",
        [
            ("PT01", 2000, 290),
            ("PT01", 1200, 174),
            ("PT02", 2000, 290),
            ("PT02", 1200, 174),
        ],
    )
    @pytest.mark.asyncio
    async def test_set_PT01(self, sensor, simulatedValue, scaledHmiValue):
        await my_cdu.set_array_int(sensor, simulatedValue)
        sleep(3)
        readVal = await my_cdu.read_array_int(sensor + "_scaled")
        assert readVal == scaledHmiValue

    # @pytest.mark.asyncio
    # async def test_alarm_47(self):
    #     await my_cdu.set_int("pressures", SimulatedPressures.PT01.value, 6000)
    #     await my_cdu.set_ack_and_clear_alarms()
    #     sleep(3)

    #     initResp = await my_cdu.read_alarm(47)
    #     await my_cdu.set_int("pressures", SimulatedPressures.PT01.value, 21000)

    #     sleep(3)
    #     finalResp = await my_cdu.read_alarm(47)
    #     assert (initResp, finalResp) == (False, True)
