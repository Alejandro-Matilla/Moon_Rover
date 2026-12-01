"""Run on Pico 2 with wheels lifted. Press Ctrl+C to stop."""
import time
from motors import Motors
from deployment import Stepper_deployer
from initialize import mission_started

motors = Motors()
stepper = Stepper_deployer()
while True:
    if mission_started():
        print('Starting mission')
        time.sleep(0.5)
        break
        
print('Forward')
motors.forward(0.5)
stepper.full_extend()
time.sleep(1)
motors.stop()
time.sleep(1)

print('Backward')
motors.backward(0.5)
time.sleep(1)
motors.stop()
time.sleep(1)

print('Turn left')
motors.turn_left(0.5)
time.sleep(1)
motors.stop()
time.sleep(1)

print('Turn right')
motors.turn_right(0.5)
time.sleep(1)
motors.stop()
print('Test complete')
motors.deinit()
