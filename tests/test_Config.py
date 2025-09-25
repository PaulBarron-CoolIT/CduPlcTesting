import pytest
import pytest_asyncio
from time import sleep
from cdu import *
from opcua_wrapper import *
from constants import *

my_cdu = BaseCDU(OpcuaCduInterface(host_ip, opc_port))

@pytest_asyncio.fixture(scope="function")
async def initialise():
    my_cdu.set_ack_and_clear_alarms
    return


@pytest.mark.usefixtures("initialise")
class Test_Config:
    @pytest.mark.asyncio
    async def test_set_use_preset_parameter(self):
        await my_cdu.set_sensor_fail_mode_pump(0)
        await my_cdu.set_array_int("FT01", -1000)
        await my_cdu.set_array_int("PT01", -1000)
        await my_cdu.set_array_int("PT02", -1000)
        # await my_cdu.set_array_int("FT01", 600)
        # await my_cdu.set_array_int("PT01", 1200)
        # await my_cdu.set_array_int("PT02", 1200)
        speed1 = await my_cdu.read_int("P31CommandedSpeed")
        speed2 = await my_cdu.read_int("P31CommandedSpeed")
        assert (speed1, speed2) == (5600, 5600)

    @pytest.mark.asyncio
    async def test_set_use_last_known(self):
        await my_cdu.set_sensor_fail_mode_pump(1)
        await my_cdu.set_array_int("FT01", -1000)
        await my_cdu.set_array_int("PT01", -1000)
        await my_cdu.set_array_int("PT02", -1000)
        speed1 = await my_cdu.read_int("P31CommandedSpeed")
        speed2 = await my_cdu.read_int("P31CommandedSpeed")
        assert (speed1, speed2) == (5600, 5600)