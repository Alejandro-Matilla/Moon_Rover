
# main.py - Raspberry Pi Pico 2
# Simplified mission controller

from config import *
from motors import Motors
from navigation import Navigation
from sensors import Ultrasonic
from deployment import Stepper_deployer
from lights import Lights
# from camera import Camera
from initialize import mission_started
import time

WAITING = 0
DEPLOYING = 1
LANDED = 2
SEARCHING = 3
ALIGNING = 4
APPROACHING = 5
COMPLETE = 6
ERROR = 7

state = WAITING

# Hardware objects will be initialized here:
motors = Motors()
ultrasonic = Ultrasonic()
deployment = Stepper_deployer()
lights = Lights(False)
navigation = Navigation(motors)
# camera = Camera()

def update_mission():
    global state

    if state == WAITING:
        print("WAITING...")
        if mission_started():
            print("MISSION STARTED CHECKING HEIGHT")
            state = DEPLOYING

    elif state == DEPLOYING:
        ultrasonic.update()
        print(ultrasonic.distance_cm)

        

        if ultrasonic.landed:
            print("WE ARE CLOSE ENOUGH STARTING DEPLOYMENT")
            state = LANDED
            

    elif state == LANDED:
        deployment.full_extend()
        print("DONE WITH DEPLOYMENT")
        state = SEARCHING

        # if deployment.isready:
        #     lights.on()
        #     state = SEARCHING
            
    elif state == SEARCHING:
        print("STARTING SEARCH")
        navigation.search()
        time.sleep(5)
        print("DONE WITH SEARCH")
        motors.stop()
        state = COMPLETE

    #     # if camera.tag_detected():
    #     #     motors.stop()
    #     #     state = ALIGNING

    # elif state == ALIGNING:
    #     if not camera.tag_detected():
    #         motors.stop()
    #         state = SEARCHING

    #     # elif navigation.align(camera.tag["x"]): # This throws an error because it is initialized as None
    #         state = APPROACHING

    # elif state == APPROACHING:
    #     if not camera.tag_detected():
    #         motors.stop()
    #         state = SEARCHING

    #     elif navigation.approach(camera.distance_cm()):
    #         state = COMPLETE

    # elif state == COMPLETE:
    #     motors.stop()

    # elif state == ERROR:
    #     motors.stop()
    #     lights.off()

while True:
    update_mission()
    time.sleep(0.2)
        
