import redfish
#import redfish_utilities
#import json


class RedfishWrapper:

    def __init__(self, host, accountName, password):
        self.REDFISH_OBJ = redfish.redfish_client(
            base_url=host, username=accountName, password=password
        )

    def connect(self):
        self.REDFISH_OBJ.login(auth="basic")

    def disconnect(self):
        self.REDFISH_OBJ.logout()

    def getState(self, path):
        response = self.REDFISH_OBJ.get(path, None)
        return response.dict["Status"]["State"]

    def get(self, path):
        response = self.REDFISH_OBJ.get(path, None)
        return response

    def patch(self, path, body):
        response = self.REDFISH_OBJ.patch(path, body=body)
        return response

        # dictionary = redfish_utilities.get_sensors(self.REDFISH_OBJ)
        # pretty = json.dumps(dictionary, indent = 4)
        # return pretty
