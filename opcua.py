import asyncio
import logging
import asyncua

_logger = logging.getLogger(__name__)


class myOpcUa:

    url = ""

    def __init__(self, ip, port):
        self.url = "opc.tcp://" + ip + ":" + str(port)  # 192.168.1.2:48020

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


# if __name__ == "__main__":
# logging.basicConfig(level=logging.INFO)

# asyncio.run(main())
