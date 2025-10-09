class SmartHome:
    def __init__(self):
        self.switched_on = False
        self.status = "on" if self.switched_on else "off"
        self.devices = []
        self.new_device = ""
        
    def max_items(self, value, low, high):
        if not (low <= value <= high):
            raise ValueError(f"Value {value} is invalid, Valid range is {low} to {high}")

    def add_device(self, device):
        device.name = self.new_device
        self.devices.append(device)
        self.new_device = ""

    def get_device(self, index: int):
        if index <= 0 or index > len(self.devices):
            raise ValueError(f"Invalid index {index}, enter a valid value")
        return self.devices[index - 1]

    def remove_device(self, index: int):
        device = self.get_device(index)
        if device in self.devices:
            self.devices.remove(device)

    def edit_device(self, index: int):
        device = self.get_device(index)
        if isinstance(device, SmartPlug):
            new_consumption_rate = int(input("Enter new consumption rate: "))
            device.max_items(new_consumption_rate, 0, 150)
            device.consumption_rate = new_consumption_rate
        elif isinstance(device, SmartTV):
            new_channel = int(input("Enter new channel: "))
            device.max_items(new_channel, 1, 734)
            device.Channel = new_channel
        elif isinstance(device, SmartDoorBell):
            device.sleep_mode = not device.sleep_mode
            

    def toggle_device(self, index: int):
        device = self.get_device(index)
        if isinstance(device, SmartDoorBell):
            device.sleep_mode = not device.sleep_mode
        else:
            device.switched_on = not device.switched_on
            device.status = "on" if device.switched_on else "off"

    def switch_all_on(self):
        for device in self.devices:
            if isinstance(device, SmartDoorBell):
                device.sleep_mode = False
            else:
                if not device.switched_on:
                    device.switched_on = True
                    device.status = "on"

    def switch_all_off(self):
        for device in self.devices:
            if isinstance(device, SmartDoorBell):
                device.sleep_mode = True
            else:
                if device.switched_on:
                    device.switched_on = False
                    device.status = "off"

    def __str__(self):
        return f"SmartHome with {len(self.devices)} devices:\n" + "\n".join(f"{i + 1}- {str(device)}" for i, device in enumerate(self.devices))

class SmartPlug(SmartHome):
    def __init__(self, consumption_rate: int):
        super().__init__()
        self.max_items(consumption_rate, 0, 150)
        self.consumption_rate = consumption_rate

    def __str__(self):
        return f"Smart plug is {self.status} with consumption rate of {self.consumption_rate}"

class SmartTV(SmartHome):
    def __init__(self, Channel: int = 1):
        super().__init__()
        self.max_items(Channel, 1, 734)
        self.Channel = Channel

    def __str__(self):
        return f"Smart TV is {self.status} and is on channel {self.Channel}"

class SmartDoorBell(SmartHome):
    def __init__(self, sleep_mode: bool):
        super().__init__()
        self.sleep_mode = sleep_mode

    def __str__(self):
        mode = "asleep" if self.sleep_mode else "awake"
        return f"Smart doorbell is {mode}"

if __name__ == "__main__":
    
    smarthome = SmartHome()
    smart_plug = SmartPlug(50)
    smart_tv = SmartTV(5)
    smart_door_bell = SmartDoorBell(True)

    smarthome.add_device(smart_plug)
    smarthome.add_device(smart_tv)
    smarthome.add_device(smart_door_bell)

    #smarthome.remove_device(1)
 
    #print(smarthome)
    #print(smarthome.get_device(1))
    #print(smarthome.get_device(2))
    #print(smarthome.get_device(3))
    #smarthome.toggle_device(1)
    #smarthome.toggle_device(2)
    #smarthome.toggle_device(3)
    #smarthome.switch_all_on()
    #print(smarthome)
    #smarthome.switch_all_off()
    #print(smarthome)
    #SmartPlug(160)
    #smarthome.edit_device(1)
    print(smarthome)

      