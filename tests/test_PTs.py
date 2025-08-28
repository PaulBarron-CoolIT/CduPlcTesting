import pytest
import CDU
from time import sleep

cdu = CDU.CDU_General()

class Test_PTs:
    @pytest.mark.parametrize("sensor, scaledOutput, simulatedValue, scaledHmiValue", 
                             [("PT01", "scaledHmiPT01", 4000, 0), 
                              ("PT01", "scaledHmiPT01", 20000, 1450)])
    @pytest.mark.asyncio
    async def test_set_PT(self, sensor, scaledOutput, simulatedValue, scaledHmiValue):
        await cdu.setInt(sensor, simulatedValue)
        sleep(3)
        readVal = await cdu.readInt(scaledOutput)
        assert readVal  == scaledHmiValue

    @pytest.mark.asyncio
    async def test_alarm47(self):
        await cdu.setInt("PT01", 6000)
        await cdu.setAckAndClearAlarms()
        sleep(3)

        initResp = await cdu.readAlarm(47)
        await cdu.setInt("PT01", 21000)

        sleep(3)
        finalResp = await cdu.readAlarm(47)
        assert (initResp, finalResp) == (False, True)