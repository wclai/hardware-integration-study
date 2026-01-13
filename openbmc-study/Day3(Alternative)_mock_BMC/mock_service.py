import dbus
import dbus.service
import dbus.mainloop.glib
from gi.repository import GLib

class PowerControlService(dbus.service.Object):
    def __init__(self, bus, path):
        # Initialize the D-Bus object on the specified path
        super(PowerControlService, self).__init__(bus, path)
        self._status = "On"

    @dbus.service.method("xyz.openbmc_project.Control.Power", interface_keyword='interface')
    def GetStatus(self, interface):
        """Returns the current power status"""
        print(f"Method GetStatus called on {interface}")
        return self._status

    @dbus.service.method("xyz.openbmc_project.Control.Power", in_signature='s')
    def SetStatus(self, new_status):
        """Sets the power status (e.g., On/Off)"""
        self._status = new_status
        print(f"Power status updated to: {self._status}")
        return f"Success: Power is now {self._status}"

if __name__ == '__main__':
    # Set up the main loop for D-Bus
    dbus.mainloop.glib.DBusGMainLoop(set_as_default=True)
    
    # Connect to the Session Bus (use SystemBus for real BMC)
    bus = dbus.SessionBus()
    
    # Define the service name
    name = dbus.service.BusName("xyz.openbmc_project.Power.Control", bus)
    
    # Create the object
    path = "/xyz/openbmc_project/control/host0"
    obj = PowerControlService(bus, path)
    
    print(f"Mock Power Service is running on {path}...")
    
    loop = GLib.MainLoop()
    loop.run()