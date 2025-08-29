from pymodbus.client import ModbusSerialClient
import asyncio
from constants import BmsHoldRegisterAddress
from constants import TestAutomationHoldRegisterAddress


async def test():
    client = ModbusSerialClient(port="COM5")

    client.connect()

    resp = client.read_holding_registers(BmsHoldRegisterAddress.SecondaryTempSP.value)
    print(resp.registers[0])

    client.close()


async def main():
    await test()


if __name__ == "__main__":
    asyncio.run(main())
