import machine
import utime

led_pin = machine.Pin(25, machine.Pin.OUT)

for i in range(3):
    print("Blink", i + 1)
    
    led_pin.value(1)
    utime.sleep(3)
    led_pin.value(0)
    utime.sleep(3)
    
print("3 times a charm!")