from config import THRESHOLD
from hardware.ldr_reader import get_ldr_value
from hardware.led_control import light_on, light_off

def main():
    print("🌆 Smart Street Light System Started")

    while True:
        ldr_value = get_ldr_value()
        print(f"LDR Value: {ldr_value}")

        if ldr_value < THRESHOLD:
            print("🌙 Dark → Light ON")
            light_on()
        else:
            print("☀️ Bright → Light OFF")
            light_off()


if __name__ == "__main__":
    main()