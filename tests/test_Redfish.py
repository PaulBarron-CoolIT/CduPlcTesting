import pytest
import pytest_asyncio
from cdu import BaseCDU
from time import sleep
from opcua_wrapper import *
from constants import *
from redfish_wrapper import *

my_cdu = BaseCDU(OpcuaWrapper(host_ip, opc_port))

myRedfish = RedfishWrapper(login_host, login_account, login_password)

@pytest_asyncio.fixture(scope="session")
async def redfishSetup():
    myRedfish.connect()
    yield
    myRedfish.patch(
        pathRoot + "ThermalEquipment/CDUs/CHx1500/Actions/CoolingUnit.SetMode",
        bodyEnabled,
    )
    myRedfish.disconnect()

@pytest_asyncio.fixture()
async def reset_default_dp():
    defaultDpSetpoint = 50
    yield
    myRedfish.patch(pathRoot + pathDpSetpoint, {"SetPoint": defaultDpSetpoint})
    # Todo set Flow setpoint back to default        myRedfish.patch(pathRoot + pathFlowSetpoint, {"SetPoint": setpoint})
    # Todo set Temp setpoint back to default        myRedfish.patch(pathRoot + pathTempSetpoint, {"SetPoint": setpoint})
    my_cdu.set_ack_and_clear_alarms()

@pytest.mark.usefixtures("redfishSetup")
class Test_RedFish:

    @pytest.mark.asyncio
    async def test_set_CoolingUnit_SetMode_Enabled_with_Redfish(self):
        myRedfish.patch(
            pathRoot + "ThermalEquipment/CDUs/CHx1500/Actions/CoolingUnit.SetMode",
            bodyEnabled,
        )
        response = myRedfish.getState(pathRoot + "ThermalEquipment/CDUs/CHx1500")
        print(response)
        assert response == bodyEnabled.get("Mode")

    @pytest.mark.asyncio
    async def test_set_CoolingUnit_SetMode_Disabled_with_Redfish(self):
        myRedfish.patch(
            pathRoot + "ThermalEquipment/CDUs/CHx1500/Actions/CoolingUnit.SetMode",
            bodyDisabled,
        )
        response = myRedfish.getState(pathRoot + "ThermalEquipment/CDUs/CHx1500")
        print(response)
        assert response == bodyDisabled.get("Mode")

    @pytest.mark.asyncio
    async def test_set_Flow_to_Automatic_and_DP_to_Disabled(self):
        # Act
        myRedfish.patch(pathRoot + pathFlowSetpoint, {"ControlMode": automaticState})
        myRedfish.patch(pathRoot + pathDpSetpoint, {"ControlMode": disabledState})

        resp1 = myRedfish.get(pathRoot + pathFlowSetpoint)
        flowControlMode = resp1.dict["ControlMode"]
        resp2 = myRedfish.get(pathRoot + pathDpSetpoint)
        dpControlMode = resp2.dict["ControlMode"]

        # Assert
        assert (flowControlMode, dpControlMode) == (automaticState, disabledState)

    @pytest.mark.parametrize("setpoint", [101, 1000, 2199])
    @pytest.mark.asyncio
    async def test_set_Flow_setpoint(self, setpoint):
        # Act
        myRedfish.patch(pathRoot + pathFlowSetpoint, {"SetPoint": setpoint})
        setPointReadback = myRedfish.get(pathRoot + pathFlowSetpoint).dict["SetPoint"]
        sleep(2)

        # Assert
        assert setPointReadback == setpoint

    @pytest.mark.parametrize("setpoint", [10, 54, 40])
    @pytest.mark.asyncio
    async def test_set_Temp_setpoint(self, setpoint):
        # Act
        myRedfish.patch(pathRoot + pathTempSetpoint, {"SetPoint": setpoint})
        setPointReadback = myRedfish.get(pathRoot + pathTempSetpoint).dict["SetPoint"]
        sleep(2)

        # Assert
        assert setPointReadback == setpoint

    @pytest.mark.asyncio
    async def test_set_Flow_to_Disabled_and_DP_to_Automatic(self):
        # Act
        myRedfish.patch(pathRoot + pathFlowSetpoint, {"ControlMode": disabledState})
        myRedfish.patch(pathRoot + pathDpSetpoint, {"ControlMode": automaticState})

        resp1 = myRedfish.get(pathRoot + pathFlowSetpoint)
        flowControlMode = resp1.dict["ControlMode"]
        resp2 = myRedfish.get(pathRoot + pathDpSetpoint)
        dpControlMode = resp2.dict["ControlMode"]

        # Assert
        assert (flowControlMode, dpControlMode) == (disabledState, automaticState)

    @pytest.mark.parametrize(
        "setpoint", [34.5, 320]
    )  # Redish standard is kPa: Default range 34.5-344.7
    @pytest.mark.asyncio
    async def test_set_DP_setpoint(self, setpoint):
        # Act
        myRedfish.patch(pathRoot + pathDpSetpoint, {"SetPoint": setpoint})
        setPointReadback = myRedfish.get(pathRoot + pathDpSetpoint).dict["SetPoint"]
        sleep(2)

        # Assert
        assert setPointReadback == setpoint

    @pytest.mark.asyncio
    async def test_set_both_Flow_and_DP_to_disabled(self):
        myRedfish.patch(pathRoot + pathFlowSetpoint, {"ControlMode": disabledState})
        sleep(2)
        myRedfish.patch(pathRoot + pathDpSetpoint, {"ControlMode": disabledState})
        sleep(2)

        resp1 = myRedfish.get(pathRoot + pathFlowSetpoint)
        flowControlMode = resp1.dict["ControlMode"]
        resp2 = myRedfish.get(pathRoot + pathDpSetpoint)
        dpControlMode = resp2.dict["ControlMode"]
        print(flowControlMode, dpControlMode)

        # Assert
        assert (flowControlMode, dpControlMode) == (automaticState, disabledState)

    @pytest.mark.asyncio
    async def test_set_both_Flow_and_DP_to_automatic(self):
        myRedfish.patch(pathRoot + pathFlowSetpoint, {"ControlMode": automaticState})
        sleep(2)
        myRedfish.patch(pathRoot + pathDpSetpoint, {"ControlMode": automaticState})
        sleep(2)

        resp1 = myRedfish.get(pathRoot + pathFlowSetpoint)
        flowControlMode = resp1.dict["ControlMode"]
        resp2 = myRedfish.get(pathRoot + pathDpSetpoint)
        dpControlMode = resp2.dict["ControlMode"]
        print(flowControlMode, dpControlMode)

        # Assert
        assert (flowControlMode, dpControlMode) == (disabledState, automaticState)

    @pytest.mark.usefixtures('reset_default_dp')
    @pytest.mark.parametrize(
        "setpoint", [20, 350]
    )  # Redfish standard is kPa: Default range 34.5-344.7
    @pytest.mark.asyncio
    async def test_set_DP_setpoint_out_of_range_results_in_alarm_276_active(
        self, setpoint
    ):
        # Arrange
        alarmNum = 276
        initAlarm = await my_cdu.read_alarm(alarmNum)

        # Act
        myRedfish.patch(pathRoot + pathDpSetpoint, {"SetPoint": setpoint})
        sleep(4)

        # Assert
        finalAlarm = await my_cdu.read_alarm(alarmNum)
        await my_cdu.set_ack_and_clear_alarms()
        sleep(5)
        assert (initAlarm, finalAlarm) == (False, True)
