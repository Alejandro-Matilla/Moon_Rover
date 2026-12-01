from deployment import Stepper_deployer 
from sensors import Ultrasonic
from lights import Lights
import time
from motors import Motors
from navigation import Navigation

stepper = Stepper_deployer()
stepper.full_extend()
