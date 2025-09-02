from enum import Enum
from opcua_wrapper import *
from constants import *
from async_property import *

ns = 4
nodeidRoot = "Root"
nodeidSimulatedInputs = "SimulatedInputs_RawValues"
nodeidDigital = "SimulatedInputs_RawValues.digital"
nodeidAlarm = "Alarm_State_"
nodeidInt = "PT01"
nodeidAckAndClear = "clearAndAckAlarms"


def Create_node_id(endpoint):
    return "ns=" + str(ns) + ";" + "s=" + nodeidRoot + "." + endpoint

class MyCDU:
    def __init__(self, comms):
        self.commsInterface = comms
    
    @async_property
    async def LT11(self):
        return await self.commsInterface.read_array_bit(
            Create_node_id(nodeidDigital), SimulatedDigitals.LT11
        )

    @async_property
    async def LT12(self):
        return await self.commsInterface.read_array_bit(
            Create_node_id(nodeidDigital), SimulatedDigitals.LT12
        )
    
    @async_property
    async def LT13(self):
        return await self.commsInterface.read_array_bit(
            Create_node_id(nodeidDigital), SimulatedDigitals.LT13
        )
    
    @async_property
    async def PT01(self):
        return await self.commsInterface.read_int(Create_node_id("scaledHmiPT01"))
    
    async def set_ack_and_clear_alarms(self):
        await self.commsInterface.write_bit(Create_node_id(nodeidAckAndClear), True)

    async def set_LT11(self, writeVal):
        await self.commsInterface.write_array_bit(
            Create_node_id(nodeidDigital), SimulatedDigitals.LT11, writeVal
        )

    async def set_LT12(self, writeVal):
        await self.commsInterface.write_array_bit(
            Create_node_id(nodeidDigital), SimulatedDigitals.LT12, writeVal
        )

    async def set_LT13(self, writeVal):
        await self.commsInterface.write_array_bit(
            Create_node_id(nodeidDigital), SimulatedDigitals.LT13, writeVal
        )

    async def set_int(self, nodeid, writeVal):
        await self.commsInterface.write_int(Create_node_id(nodeid), writeVal)

    async def set_simulated_int(self, nodeid, index, writeVal):
        await self.commsInterface.write_array_int(
            Create_node_id(nodeidSimulatedInputs + "." + nodeid), index, writeVal
        )

    # async def read_LT11(self):
    #     return await self.commsInterface.read_array_bit(
    #         Create_node_id(nodeidDigital), SimulatedDigitals.LT11
    #     )

    # async def read_LT12(self):
    #     return await self.commsInterface.read_array_bit(
    #         Create_node_id(nodeidDigital), SimulatedDigitals.LT12
    #     )

    async def read_alarm(self, alarmNum):
        return await self.commsInterface.read_bit(
            Create_node_id(nodeidAlarm + str(alarmNum))
        )

    async def read_int(self, nodeid):
        return await self.commsInterface.read_int(Create_node_id(nodeid))
