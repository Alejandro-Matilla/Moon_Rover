# Constants for the initialization
BUTTON = 16
PULLUP = False # True for Pull-up resistor, False for Pull-down resistor

# Code for the ultrasonic range finder
ULTRASONIC_TRIG = 10
ULTRASONIC_ECHO = 11
ULTRASONIC_INTERVAL_MS = 60
ULTRASONIC_TIMEOUT_US = 30000
LANDING_HEIGHT_CM = 30.0
LANDING_CONFIRMATIONS = 3

# Defining constants for the stepper motor deploymenr
STEPPER_CHANNEL_A = 11
STEPPER_CHANNEL_B = 12
STEPPER_CHANNEL_C = 13
STEPPER_CHANNEL_D = 14
STEPPER_PWM_A = 10 # Can be connected to Power
STEPPER_PWM_B = 15 # Can be connected to Power
SEQUENCE_FULL_STEP = [
    (1,0,1,0),
    (0,1,1,0),
    (0,1,0,1),
    (1,0,0,1)
]
SEQUENCE_HALF_STEP = [
    (1,0,0,0),
    (1,1,0,0),
    (0,1,0,0),
    (0,1,1,0),
    (0,0,1,0),
    (0,0,1,1),
    (0,0,0,1),
    (1,0,0,1)
]

DEGREES = 1080
DEGREES_PER_STEP_FULLSTEP = 360/200
DEGREES_PER_STEP_HALFSTEP = 360/400
RPMS = 80
DEGREES_CHOSEN = DEGREES_PER_STEP_FULLSTEP
STEPS = DEGREES/DEGREES_CHOSEN
DELAY = DEGREES_CHOSEN * 60 / (360 * RPMS)

# Constants for the LEDs
LED = 16

# Pico 2 GPIO mapping for TB6612FNG for the dc motor
AIN1 = 4
AIN2 = 3
PWMA = 2
BIN1 = 6
BIN2 = 7
PWMB = 8
STBY = 9
PWM_FREQUENCY_HZ = 20000

# COnstants for the Camera
WIDTH = 20 # TODO: Replace with actual width in cm of the printed tag
FOCAL_LENGTH = 116.67
# Flip either direction if its side drives backwards.
# Code for the search and align
LEFT_INVERT = False
RIGHT_INVERT = False
IMAGE_WIDTH = 200
ALIGNMENT_TOLERANCE_PX = 10
ALIGN_SPEED = 0.5
SEARCH_SPEED = 0.2
APPROACH_SPEED = 0.1


