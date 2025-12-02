import asyncio
import logging
import asyncua
from comms_interface import *
import yaml

_logger = logging.getLogger(__name__)

nodeidAlarm = "Alarm_State_"

def Create_node_id(endpoint):
    ns = 4
    return "ns=" + str(ns) + ";" + "s=" + "Root" + "." + endpoint

class OpcuaCduInterface(CommsInterface):
    def __init__(self, ip, port, yaml_file):
        self.url = "opc.tcp://" + ip + ":" + str(port)
        with open(yaml_file, "r") as f:
            config = yaml.safe_load(f)
        self.comms_data = config["CDU"]["sensors"]

    async def read_bit(self, label):
        nodeId = Create_node_id(label)
        async with asyncua.Client(url=self.url) as client:
            node = client.get_node(nodeId)
            return await node.read_value()
        
    async def write_bit(self, label, writeVal):
        nodeId = Create_node_id(label)
        async with asyncua.Client(url=self.url) as client:
            node = client.get_node(nodeId)
            datavalue = asyncua.ua.DataValue(
                asyncua.ua.Variant(writeVal, asyncua.ua.VariantType.Boolean)
            )
            await node.set_value(datavalue)
            return
        
    async def read_array_bit(self, label):
        nodeId = Create_node_id(self.comms_data[label]["opcua_endpoint"])
        async with asyncua.Client(url=self.url) as client:
            nodeArray = client.get_node(nodeId)
            list = await nodeArray.read_value()
            index = self.comms_data[label]["opcua_array_bit"]
            return list[index]

    async def write_array_bit(self, label, writeVal):
        nodeId = Create_node_id(self.comms_data[label]["opcua_endpoint"])
        async with asyncua.Client(url=self.url) as client:
            node = client.get_node(nodeId)
            array = await node.read_value()
            index = self.comms_data[label]["opcua_array_bit"]
            array[index] = writeVal
            datavalue = asyncua.ua.DataValue(
                asyncua.ua.Variant(array, asyncua.ua.VariantType.Boolean)
            )
            await node.set_value(datavalue)
            return

    async def read_int(self, label):
        nodeId = Create_node_id(self.comms_data[label]["opcua_endpoint"])
        async with asyncua.Client(url=self.url) as client:
            node = client.get_node(nodeId)
            return await node.read_value()

    async def write_int(self, label, writeVal):
        nodeId = Create_node_id(self.comms_data[label]["opcua_endpoint"])
        async with asyncua.Client(url=self.url) as client:
            node = client.get_node(nodeId)
            datavalue = asyncua.ua.DataValue(
                asyncua.ua.Variant(writeVal, asyncua.ua.VariantType.Int16)
            )
            await node.set_value(datavalue)
            return
        
    async def read_array_int(self, label):
        nodeId = Create_node_id(self.comms_data[label]["opcua_endpoint"])
        index = self.comms_data[label]["opcua_array_bit"]
        async with asyncua.Client(url=self.url) as client:
            nodeArray = client.get_node(nodeId)
            list = await nodeArray.read_value()
            return list[index]

    async def write_array_int(self, label, writeVal):
        nodeId = Create_node_id(self.comms_data[label]["opcua_endpoint"])
        index = self.comms_data[label]["opcua_array_bit"]
        async with asyncua.Client(url=self.url) as client:
            node = client.get_node(nodeId)
            array = await node.read_value()
            array[index] = writeVal
            datavalue = asyncua.ua.DataValue(
                asyncua.ua.Variant(array, asyncua.ua.VariantType.Int16)
            )
            await node.set_value(datavalue)
            return
        
    async def write_byte(self, label, writeVal):
        nodeId = Create_node_id(self.comms_data[label]["opcua_endpoint"])
        async with asyncua.Client(url=self.url) as client:
            node = client.get_node(nodeId)
            datavalue = asyncua.ua.DataValue(
                asyncua.ua.Variant(writeVal, asyncua.ua.VariantType.Byte)
            )
            await node.set_value(datavalue)
            return
        







class OpcuaWrapper():

    def __init__(self, ip, port):
        self.url = "opc.tcp://" + ip + ":" + str(port)

    async def read_bit(self, nodeid):
        async with asyncua.Client(url=self.url) as client:
            node = client.get_node(nodeid)
            return await node.read_value()

    async def read_array_bit(self, nodeid, index):
        async with asyncua.Client(url=self.url) as client:
            nodeArray = client.get_node(nodeid)
            list = await nodeArray.read_value()
            return list[index.value]

    async def write_bit(self, nodeid, writeVal):
        async with asyncua.Client(url=self.url) as client:
            node = client.get_node(nodeid)
            datavalue = asyncua.ua.DataValue(
                asyncua.ua.Variant(writeVal, asyncua.ua.VariantType.Boolean)
            )
            await node.set_value(datavalue)
            return await node.read_value()

    async def write_array_bit(self, nodeid, arrayIndex, writeVal):
        async with asyncua.Client(url=self.url) as client:
            node = client.get_node(nodeid)
            array = await node.read_value()
            array[arrayIndex.value] = writeVal
            datavalue = asyncua.ua.DataValue(
                asyncua.ua.Variant(array, asyncua.ua.VariantType.Boolean)
            )
            await node.set_value(datavalue)
            return array[arrayIndex.value]

    async def read_int(self, nodeid):
        async with asyncua.Client(url=self.url) as client:
            node = client.get_node(nodeid)
            return await node.read_value()

    async def read_array_int(self, nodeid, index):
        async with asyncua.Client(url=self.url) as client:
            nodeArray = client.get_node(nodeid)
            list = await nodeArray.read_value()
            return list[index.value]

    async def write_int(self, nodeid, writeVal):
        async with asyncua.Client(url=self.url) as client:
            node = client.get_node(nodeid)
            datavalue = asyncua.ua.DataValue(
                asyncua.ua.Variant(writeVal, asyncua.ua.VariantType.Int16)
            )
            await node.set_value(datavalue)
            return await node.read_value()

    async def write_array_int(self, nodeid, arrayIndex, writeVal):
        async with asyncua.Client(url=self.url) as client:
            node = client.get_node(nodeid)
            array = await node.read_value()
            array[arrayIndex] = writeVal
            datavalue = asyncua.ua.DataValue(
                asyncua.ua.Variant(array, asyncua.ua.VariantType.Int16)
            )
            await node.set_value(datavalue)
            return array[arrayIndex]


class SubHandler:
    """
    Subscription Handler. To receive events from server for a subscription
    data_change and event methods are called directly from receiving thread.
    Do not do expensive, slow or network operation there. Create another
    thread if you need to do such a thing
    """

    def datachange_notification(self, node, val, data):
        print("New data change event", node, val)

    def event_notification(self, event):
        print("New event", event)

    # async def main():
    # async with asyncua.Client(url=url) as client:
    # _logger.info("Root node is: %r", client.nodes.root)
    # _logger.info("Objects node is: %r", client.nodes.objects)

    # Node objects have methods to read and write node attributes as well as browse or populate address space
    # _logger.info("Children of root are: %r", await client.nodes.root.get_children())

    # get a specific node knowing its node id
    # var = client.get_node(ua.NodeId(1002, 2))
    # var = client.get_node("ns=3;i=2002")
    # print(var)
    # await var.read_data_value() # get value of node as a DataValue object
    # await var.read_value() # get value of node as a python builtin
    # await var.write_value(ua.Variant([23], ua.VariantType.Int64)) #set node value using explicit data type
    # await var.write_value(3.9) # set node value using implicit data type

    # Now getting a variable node using its browse path
    # myvar = await client.nodes.root.get_child("/Objects/2:MyObject/2:MyVariable")
    # obj = await client.nodes.root.get_child("Objects/2:MyObject")
    # _logger.info("myvar is: %r", myvar)

async def main():

    # Client setup and connection
    client = asyncua.Client("opc.tcp://localhost:4840/freeopcua/server/")

    try:
        client.connect()
        # Get a node to subscribe to
        my_variable = client.get_node("ns=2;i=2") # Example node ID

        # Create a subscription with the handler and subscribe to data changes
        handler = SubHandler()
        sub = client.create_subscription(500, handler) # 500ms publishing interval
        handle = sub.subscribe_data_change(my_variable)

        # Keep the client running to receive notifications
        import time
        while True:
            time.sleep(1)

    finally:
        client.disconnect()

if __name__ == "__main__":
    # logging.basicConfig(level=logging.INFO)

    asyncio.run(main())