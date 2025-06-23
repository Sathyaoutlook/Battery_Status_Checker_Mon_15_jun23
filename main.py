
print('5.This is the Battery Status Checker')

import psutil
import time
import platform

def check_battery():
    print("=== Battery Status Checker ===\n")
    battery = psutil.sensors_battery()

    if battery is None:
        print("Battery status not available on this system.")
        return

    plugged = "Plugged In" if battery.power_plugged else "On Battery"
    percent = battery.percent

    print(f"Battery Percentage : {percent}%")
    print(f"Power Status       : {plugged}")

    if not battery.power_plugged and percent <= 20:
        print("\n⚠️  Warning: Battery is low! Please plug in your charger.")

if __name__ == "__main__":
    check_battery()

