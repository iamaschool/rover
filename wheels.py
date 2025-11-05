from machine import Pin
import utime
motor_right_fwd=Pin(0, Pin.OUT)
motor_right_bwd=Pin(1, Pin.OUT)
motor_left_fwd=Pin(3, Pin.OUT)
motor_left_bwd=Pin(4, Pin.OUT)
frontmotor_right_fwd=Pin(12, Pin.OUT)
frontmotor_right_bwd=Pin(13, Pin.OUT)
frontmotor_left_fwd=Pin(15, Pin.OUT)
frontmotor_left_bwd=Pin(16, Pin.OUT)

motor_right_fwd.high()
motor_left_fwd.high()
frontmotor_right_fwd.high()
frontmotor_left_fwd.high()
utime.sleep(3)
motor_right_fwd.low()
motor_left_fwd.low()
frontmotor_right_fwd.low()
frontmotor_left_fwd.low()

utime.sleep(1)
