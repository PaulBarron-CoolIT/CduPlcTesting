from enum import Enum
from opcua import myOpcUa
from constants import SimulatedDigitals

ns = 4
nodeidRoot = "Root"
nodeidSimulatedInputs = "SimulatedInputs_RawValues"
nodeidDigital = "SimulatedInputs_RawValues.digital"
nodeidAlarm = "Alarm_State_"
nodeidInt = "PT01"
nodeidAckAndClear = "clearAndAckAlarms"


def Create_NodeId(endpoint):
    return "ns=" + str(ns) + ";" + "s=" + nodeidRoot + "." + endpoint


class CDU:
    commsInterface = myOpcUa("192.168.1.2", 48020)

    def __init__(self):
        pass

    @classmethod
    async def setAckAndClearAlarms(self):
        await self.commsInterface.writeBit(Create_NodeId(nodeidAckAndClear), True)

    @classmethod
    async def setLT11(self, writeVal):
        await self.commsInterface.writeArrayBit(
            Create_NodeId(nodeidDigital), SimulatedDigitals.LT11, writeVal
        )

    @classmethod
    async def setLT12(self, writeVal):
        await self.commsInterface.writeArrayBit(
            Create_NodeId(nodeidDigital), SimulatedDigitals.LT12, writeVal
        )

    @classmethod
    async def setLT13(self, writeVal):
        await self.commsInterface.writeArrayBit(
            Create_NodeId(nodeidDigital), SimulatedDigitals.LT13, writeVal
        )

    @classmethod
    async def setInt(self, nodeid, writeVal):
        await self.commsInterface.writeInt(Create_NodeId(nodeid), writeVal)

    @classmethod
    async def setSimulatedInt(self, nodeid, index, writeVal):
        await self.commsInterface.writeArrayInt(
            Create_NodeId(nodeidSimulatedInputs + "." + nodeid), index, writeVal
        )

    @classmethod
    async def readLT11(self):
        return await self.commsInterface.readArrayBit(
            Create_NodeId(nodeidDigital), SimulatedDigitals.LT11
        )

    @classmethod
    async def readLT12(self):
        return await self.commsInterface.readArrayBit(
            Create_NodeId(nodeidDigital), SimulatedDigitals.LT12
        )

    @classmethod
    async def readAlarm(self, alarmNum):
        return await self.commsInterface.readBit(
            Create_NodeId(nodeidAlarm + str(alarmNum))
        )

    @classmethod
    async def readInt(self, nodeid):
        return await self.commsInterface.readInt(Create_NodeId(nodeid))
