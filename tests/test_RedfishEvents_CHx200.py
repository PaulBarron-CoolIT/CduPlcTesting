import sys
import os
relative_path = os.path.join('.')
sys.path.append(relative_path)
relative_path = os.path.join('.', 'redfish-testing', 'Validation')
sys.path.append(relative_path)

import pytest
import pytest_asyncio
from time import sleep
from cdu import *
from opcua_wrapper import *
from constants_CHx200 import *

from event_listener import EventListener
from event_subscription import EventSubscriptionManager
from redfish_handler import RedfishConnection

@pytest_asyncio.fixture(scope="class")
async def cdu():
    cdu = BaseCDU(OpcuaCduInterface(host_ip, opc_port, "cdu_config_CHx200.yaml"))
    await cdu.set_array_int("PT31", 1200)
    await cdu.set_array_int("PT32", 1200)
    await cdu.set_array_int("TT31", 1200)
    await cdu.set_array_int("TT32", 1200)
    yield cdu
    sleep(1)

@pytest_asyncio.fixture(scope="class")
async def listener():
    conn = RedfishConnection(host_ip, "CoolIT", "CITRDFSH567")

    # Create subscription manager
    subscription_mgr = EventSubscriptionManager(conn)
    
    # Create subscription
    success, sub_id, message = subscription_mgr.create_subscription(
        port=8080,
        event_types=None
    )

    listener = EventListener(port=8080)        
    listener.start()

    yield listener  # Provides the connection to the tests
    
    subscription_mgr.delete_subscription()
    listener.stop()

@pytest.mark.usefixtures("cdu")
class Test_Sensors_CHx200:
    @pytest.mark.parametrize(
        "sensor, simulatedValue, eventMessageResult",
        [
            ("PT31", 3500, "PressureAboveUpperCautionThreshold"),
            ("PT31", 4500, "PressureAboveUpperCriticalThreshold"),
            ("PT31", 20000, "InvalidSensorReading"),
            ("PT31", 1200, "SensorRestored"),
            ("PT32", 3500, "PressureAboveUpperCautionThreshold"),
            ("PT32", 4500, "PressureAboveUpperCriticalThreshold"),
            ("PT32", 20000, "InvalidSensorReading"),
            ("PT32", 1200, "SensorRestored"),

            ("TT31", 1400, "TemperatureAboveUpperCautionThreshold"),
            ("TT31", 1500, "TemperatureAboveUpperCriticalThreshold"),
            ("TT31", 1800, "TemperatureAboveUpperFatalThreshold"),
            ("TT31", 20000, "InvalidSensorReading"),
            ("TT31", 1200, "SensorRestored"),
            ("TT32", 1400, "TemperatureAboveUpperCautionThreshold"),
            ("TT32", 1500, "TemperatureAboveUpperCriticalThreshold"),
            ("TT32", 1800, "TemperatureAboveUpperFatalThreshold"),
            ("TT32", 20000, "InvalidSensorReading"),
            ("TT32", 1200, "SensorRestored")
        ],
    )
    @pytest.mark.asyncio
    async def test_set_raw_sensor_value_results_in_redfish_event(self, sensor, simulatedValue, eventMessageResult, listener, cdu):
        listener.clear_events()

        await cdu.set_array_int(sensor, simulatedValue)
        sleep(5)

        events = listener.get_events()

        print(len(events))
        for event in events:
            message_id = event.get('message_id', 'Unknown')

        last_index = message_id.rfind('.')
        assert (message_id[last_index + 1:].strip()) == (eventMessageResult)
