from pycomm3 import CIPDriver


def read_single(name):
    with CIPDriver("192.168.1.3/10") as plc:
        return plc.read(name)


def read_multiple():
    tags = ["DINT1", "SINT1", "REAL1"]
    with CIPDriver("192.168.1.3/10") as plc:
        return plc.read(*tags)


resp = CIPDriver.discover()
print(resp)

resp = CIPDriver.list_identity("192.168.1.3")
print(resp)

driver = CIPDriver("192.168.1.3")
driver.open()

driver.generic_message

driver.close()
