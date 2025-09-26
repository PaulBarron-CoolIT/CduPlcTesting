from opcua_wrapper import *
from constants import *
from async_property import *
from abc import ABC

class BaseCDU(ABC):
    def __init__(self, comms_interface):
        self.commsInterface = comms_interface

    @async_property
    async def LT11(self):
        return await self.commsInterface.read_array_bit("LT11")

    @async_property
    async def LT12(self):
        return await self.commsInterface.read_array_bit("LT12")

    @async_property
    async def LT13(self):
        return await self.commsInterface.read_array_bit("LT13")

    @async_property
    async def PT01(self):
        return await self.commsInterface.read_array_int("PT01")

    @async_property
    async def PT02(self):
        return await self.commsInterface.read_array_int("PT02")

    @async_property
    async def FT01(self):
        return await self.commsInterface.read_array_int("FT01")   
    
    async def set_ack_and_clear_alarms(self):
        await self.commsInterface.write_bit("clearAndAckAlarms", True)

    async def set_LT11(self, writeVal):
        await self.commsInterface.write_array_bit("LT11", writeVal)

    async def set_LT12(self, writeVal):
        await self.commsInterface.write_array_bit("LT12", writeVal)

    async def set_LT13(self, writeVal):
        await self.commsInterface.write_array_bit("LT13", writeVal)

    async def read_int(self, label):
        return await self.commsInterface.read_int(label)
    
    async def set_int(self, label, writeVal):
        await self.commsInterface.write_int(label, writeVal)

    async def read_array_int(self, label):
        return await self.commsInterface.read_array_int(label)

    async def set_array_int(self, label, writeVal):
        await self.commsInterface.write_array_int(label, writeVal)

    async def read_alarm(self, alarmNum):
        return await self.commsInterface.read_bit(nodeidAlarm + str(alarmNum))
    
    async def set_sensor_fail_mode_pump(self, writeVal):
        return await self.commsInterface.write_byte("sensorFailModePump", writeVal)

    async def set_sensor_fail_mode_temp(self, writeVal):
        return await self.commsInterface.write_byte("sensorFailModeTemp", writeVal)
    
from pprint import pprint
pprint(vars(BaseCDU))