from tkinter import Tk, Frame, Button, Label, StringVar, Toplevel, BooleanVar,Entry,Checkbutton
from Back import SmartHome, SmartPlug, SmartTV, SmartDoorBell

class SmartHomeApp:
    
    def __init__(self, smart_home):
        self.smart_home = smart_home

        self.win = Tk()
        self.win.title("Smart Home Control")

        self.main_frame = Frame(self.win)
        self.main_frame.grid(
            row=0,
            column=0,
            padx=10,
            pady=10,
        )

        self.new_device_type = StringVar()

        self.device_widgets = []

    def run(self):
        self.create_widgets()
        self.win.mainloop()

    def create_widgets(self):
        self.delete_all_device_widgets()

        add_device_button = Button(
            self.main_frame,
            text="Add Device",
            command=self.add_device
        )
        add_device_button.grid(
            row=4,
            column=0,
            padx=5,
            pady=5,
            sticky='W'
        )

        turn_on_all_button = Button(
            self.main_frame,
            text="Turn On All",
            command=self.turn_on_all
        )
        turn_on_all_button.grid(
            row=0,
            column=0,
            padx=5,
            pady=5,
            sticky='W'
        )

        turn_off_all_button = Button(
            self.main_frame,
            text="Turn Off All",
            command=self.turn_off_all
        )
        turn_off_all_button.grid(
            row=0,
            column=0,
            padx=5,
            pady=5,
        )

        count = len(self.smart_home.devices)
        for i in range(count):
            device = self.smart_home.devices[i]
            device_label = Label(
                self.main_frame,
                text=str(device)
            )
            device_label.grid(
                row=i+1,
                column=0,
                padx=5,
                pady=5,
            )
            self.device_widgets.append(device_label)

            toggle_device_button = Button(
                self.main_frame,
                text="Toggle",
                command=lambda index=i+1: self.toggle_device(index)
            )
            toggle_device_button.grid(
                row=i+1,
                column=1,
                padx=5,
                pady=5,
            )
            self.device_widgets.append(toggle_device_button)

            remove_device_button = Button(
                self.main_frame,
                text="Remove",
                command=lambda index=i+1: self.remove_device(index)
            )
            remove_device_button.grid(
                row=i+1,
                column=3,
                padx=5,
                pady=5,
            )
            self.device_widgets.append(remove_device_button)

            edit_device_button = Button(
                self.main_frame,
                text="Edit",
                command=lambda index=i+1: self.edit_device(index)
            )
            edit_device_button.grid(
                row=i+1,
                column=2,
                padx=5,
                pady=5,
            )
        self.device_widgets.append(edit_device_button)

    def add_device(self):
        top = Toplevel()
        top.title("Add Device")
        top.geometry("300x150")

        Label(top, text="Select Device Type:").pack(pady=5)

        def add_smart_plug():
            self.smart_home.add_device(SmartPlug(consumption_rate=150))
            self.create_widgets()
            top.destroy()

        def add_smart_tv():
            self.smart_home.add_device(SmartTV(Channel=10))
            self.create_widgets()
            top.destroy()

        def add_smart_doorbell():
            self.smart_home.add_device(SmartDoorBell(sleep_mode=True))
            self.create_widgets()
            top.destroy()

        Button(top, text="Smart Plug", command=add_smart_plug).pack(pady=5)
        Button(top, text="Smart TV", command=add_smart_tv).pack(pady=5)
        Button(top, text="Smart DoorBell", command=add_smart_doorbell).pack(pady=5)

    def toggle_device(self, index):
        self.smart_home.toggle_device(index)
        self.create_widgets()

    def remove_device(self, index):
        self.smart_home.remove_device(index)
        self.create_widgets()

    def edit_device(self, index):
        device = self.smart_home.get_device(index)
        top = Toplevel()
        top.title("Edit Device")
        top.geometry("300x200")

        if isinstance(device, SmartPlug):
            Label(top, text="Consumption Rate:").pack(pady=5)
            consumption_rate_var = StringVar(value=str(device.consumption_rate))
            consumption_rate_entry = Entry(top, textvariable=consumption_rate_var)
            consumption_rate_entry.pack(pady=5)

            def save_changes():
                new_consumption_rate = int(consumption_rate_var.get())
                print(f"New consumption rate: {new_consumption_rate}")
                device.max_items(new_consumption_rate, 0, 150)
                device.consumption_rate = new_consumption_rate
                self.create_widgets()
                top.destroy()

        elif isinstance(device, SmartTV):
            Label(top, text="Channel:").pack(pady=5)
            channel_var = StringVar(value=str(device.Channel))
            channel_entry = Entry(top, textvariable=channel_var)
            channel_entry.pack(pady=5)

            def save_changes():
                new_channel = int(channel_var.get())
                print(f"New channel: {new_channel}")
                device.max_items(new_channel, 1, 734)
                device.Channel = new_channel
                self.create_widgets()
                top.destroy()

        elif isinstance(device, SmartDoorBell):
            Label(top, text="Sleep Mode:").pack(pady=5)
            sleep_mode_var = BooleanVar(value=device.sleep_mode)
            sleep_mode_check = Checkbutton(top, text="Sleep Mode", variable=sleep_mode_var)
            sleep_mode_check.pack(pady=5)

            def save_changes():
                new_sleep_mode = sleep_mode_var.get()
                print(f"New sleep mode: {new_sleep_mode}")
                device.sleep_mode = new_sleep_mode
                self.create_widgets()
                top.destroy()

        Button(top, text="Save", command=save_changes).pack(pady=5)
        Button(top, text="Cancel", command=top.destroy).pack(pady=5)

    def delete_all_device_widgets(self):
        for widget in self.device_widgets:
            widget.destroy()
        self.device_widgets = []

    def turn_on_all(self):
        self.smart_home.switch_all_on()
        self.create_widgets()

    def turn_off_all(self):
        self.smart_home.switch_all_off()
        self.create_widgets()

def main():
    smart_home = SmartHome()

    smart_home.add_device(SmartPlug(consumption_rate=50))
    smart_home.add_device(SmartTV(Channel=5))
    smart_home.add_device(SmartDoorBell(sleep_mode=True))

    app = SmartHomeApp(smart_home)
    app.run()


main()
