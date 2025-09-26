import pytest
import pytest_asyncio
from time import sleep
from cdu import *
from opcua_wrapper import *
from constants import *

my_cdu = BaseCDU(OpcuaCduInterface(host_ip, opc_port))

@pytest_asyncio.fixture(scope="function")
async def initialise():
    await my_cdu.set_array_int("FT01", 600)
    await my_cdu.set_array_int("PT01", 1200)
    await my_cdu.set_array_int("PT02", 1200)

    await my_cdu.set_array_int("TT31", 1040)
    await my_cdu.set_array_int("TT41", 1040)
    await my_cdu.set_array_int("PT51", 1400)
    await my_cdu.set_array_int("PT52", 1400)
    await my_cdu.set_array_int("FT61", 600)

    await my_cdu.set_ack_and_clear_alarms()
    sleep(5)
    yield
    await my_cdu.set_array_int("FT01", 600)
    await my_cdu.set_array_int("PT01", 1200)
    await my_cdu.set_array_int("PT02", 1200)

    await my_cdu.set_array_int("TT31", 1040)
    await my_cdu.set_array_int("TT41", 1040)
    await my_cdu.set_array_int("PT51", 1400)
    await my_cdu.set_array_int("PT52", 1400)
    await my_cdu.set_array_int("FT61", 600)

    await my_cdu.set_ack_and_clear_alarms()
    return

@pytest.mark.usefixtures("initialise")
class Test_Config:
    @pytest.mark.asyncio
    async def test_pump_control_use_last_known(self):
        await my_cdu.set_sensor_fail_mode_pump(1)
        await my_cdu.set_array_int("FT01", -1000)
        await my_cdu.set_array_int("PT01", -1000)
        initSpeed1 = await my_cdu.read_int("P31CommandedSpeed")
        initSpeed2 = await my_cdu.read_int("P41CommandedSpeed")
        await my_cdu.set_array_int("PT02", -1000)
        sleep(5)
        finalSpeed1 = await my_cdu.read_int("P31CommandedSpeed")
        finalSpeed2 = await my_cdu.read_int("P41CommandedSpeed")
        sleep(10)
        speedP31_2 = await my_cdu.read_int("P31CommandedSpeed")
        speedP41_2 = await my_cdu.read_int("P41CommandedSpeed")
        assert (initSpeed1, initSpeed2, speedP31_2, speedP41_2) == (finalSpeed1, finalSpeed2, finalSpeed1, finalSpeed2)

    @pytest.mark.asyncio
    async def test_pump_control_use_preset_parameter(self):
        await my_cdu.set_int("sensorFailSpeedPump", 70)
        await my_cdu.set_sensor_fail_mode_pump(0)
        await my_cdu.set_array_int("FT01", -1000)
        await my_cdu.set_array_int("PT01", -1000)
        await my_cdu.set_array_int("PT02", -1000)
        sleep(1)
        presetSpeed = await my_cdu.read_int("sensorFailSpeedPump")
        speedP31 = await my_cdu.read_int("P31CommandedSpeed")
        speedP41 = await my_cdu.read_int("P41CommandedSpeed")
        sleep(10)
        speedP31_2 = await my_cdu.read_int("P31CommandedSpeed")
        speedP41_2 = await my_cdu.read_int("P41CommandedSpeed")
        assert (speedP31, speedP41, speedP31_2, speedP41_2) == (presetSpeed, presetSpeed, presetSpeed, presetSpeed)





    @pytest.mark.asyncio
    async def test_temp_control_use_last_known(self):
        await my_cdu.set_sensor_fail_mode_temp(1)
        await my_cdu.set_array_int("TT31", -1000)
        initCmd = await my_cdu.read_int("sensorFailOutputFlowCommand")
        await my_cdu.set_array_int("TT41", -1000)
        sleep(1)
        cmd1 = await my_cdu.read_array_int("ValveCommandedPosition")
        sleep(10)
        cmd2 = await my_cdu.read_array_int("ValveCommandedPosition")
        assert (cmd1, cmd2) == (initCmd, initCmd)
        
    @pytest.mark.asyncio
    async def test_temp_control_use_preset_parameter(self):
        await my_cdu.set_sensor_fail_mode_temp(0)
        await my_cdu.set_int("sensorFailOutputFlowCommand", 30)
        await my_cdu.set_array_int("TT31", -1000)
        await my_cdu.set_array_int("TT41", -1000)
        sleep(1)
        presetOutput = await my_cdu.read_int("sensorFailOutputFlowCommand")
        output1 = await my_cdu.read_array_int("ValveCommandedPosition")
        sleep(10)
        output2 = await my_cdu.read_array_int("ValveCommandedPosition")
        assert (output1, output2) == (presetOutput, presetOutput)
