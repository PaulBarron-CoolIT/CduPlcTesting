from pyModbusTCP.client import ModbusClient
from constants import BmsHoldRegisterAddress
from constants import TestAutomationHoldRegisterAddress


class modbusWrapper:

    def __init__(self, host="192.168.1.2", port=502, unit_id=1):
        # TCP auto connect on first modbus request
        self.c = ModbusClient(host=host, port=port, unit_id=unit_id, auto_open=True)

    def read_holding_register(self, address, length=1):
        regs = self.c.read_holding_registers(address, length)

        if regs:
            print(regs)
        else:
            print("read error")

    def write_multiple_register(self, address, value):
        self.c.write_multiple_registers(address, value)

    def write_single_register(self, address, value):
        self.c.write_single_register(address, value)

    def read_coil(self, address, length=1):
        regs = self.c.read_coils(address, length)

        if regs:
            print(regs)
        else:
            print("read error")

    def write_single_coil(self):
        regs = self.c.write_single_coil()

    def write_single_coil(self):
        regs = self.c.write_multiple_coils()


def main():
    myModbusWrapper = modbusWrapper()
    myModbusWrapper.read_holding_register(BmsHoldRegisterAddress.Status.value)
    myModbusWrapper.read_holding_register(
        BmsHoldRegisterAddress.ControllerUptime.value, 2
    )
    myModbusWrapper.read_holding_register(BmsHoldRegisterAddress.ProgramVer.value)
    myModbusWrapper.read_holding_register(
        TestAutomationHoldRegisterAddress.PlcSerialNumber.value, 8
    )

    myModbusWrapper.read_coil(0, 16)


if __name__ == "__main__":
    main()
