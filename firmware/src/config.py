# Settings for the pen plotter with Pimoroni Yukon.
# Everything marked "CHECK" has not been tested on the real build.

# --- Slots ------------------------------------------------------------------
# Stepper motors run on the PWM hardware. Slots 1 and 5 share PWM channels,
# and so do slots 2 and 6. So put the two motor modules in slots 1 and 2
# and the servo in slot 3. Slot 5 is only used as input for the end switches.
SLOT_MOTOR_A = 1        # Dual Motor / Bipolar Stepper, motor A (rear left)
SLOT_MOTOR_B = 2        # Dual Motor / Bipolar Stepper, motor B (rear right)
SLOT_SERVO = 3          # Quad Servo Regulated, servo on output 1 (5 V)
SLOT_SWITCHES = 5       # Quad Servo Direct, used as inputs only

# End switches on the signal pins of the Quad Servo Direct module (index 0 = connector 1).
# Wiring: normally-closed (NC) contact between signal and GND. NEVER connect the
# middle pin (V+): it carries the Yukon input voltage (12 V).
SWITCH_X = 0            # connector 1: X left
SWITCH_Y = 2            # connector 3: Y rear

# --- Drive ------------------------------------------------------------------
FULL_STEPS_PER_REV = 200
BELT_PITCH_MM = 2.0             # GT2
PULLEY_TEETH = 20
MICROSTEPS = 8                  # software microsteps of the Pimoroni library
MM_PER_REV = BELT_PITCH_MM * PULLEY_TEETH                       # 40 mm
STEPS_PER_MM = FULL_STEPS_PER_REV / MM_PER_REV                  # 5 full steps/mm

# CoreXY: motor A moves with (X - Y), motor B with (X + Y).
# Check direction and assignment in the first test without belts (see README.md).
DIRECTION_A = 1                 # CHECK: 1 or -1
DIRECTION_B = 1                 # CHECK: 1 or -1
SWAP_MOTORS = False             # CHECK: True if X and Y run swapped

# Current: the DRV8424P limits in fixed steps, the library shapes the sine
# through the PWM duty cycle. 17HS4417: 1.7 A at 2.6 V, so approx. 1.5 ohm. At 12 V a
# duty cycle of 0.15 gives approx. 1.2 A peak at standstill, the current limit
# 1.143 A cuts off the rest. CHECK: motor temperature (hand-warm) and lost steps.
CURRENT_LIMIT_A = 1.143         # steps: 0.786, 1.143, 1.611 ...
CURRENT_SCALE = 0.15            # CHECK

# --- Travel range (mm) ------------------------------------------------------
# From the CAD model: carriage cx -215...215, gantry gy 75...407 (at the front
# the frame brackets in the corners limit the pen).
# X = 0 is at the left switch (cx -206 since 2026-12-20: X switch moved 10 mm right on the interim adapter, the carriage hit the Y carriage), Y = 0 is at gy 75, the rear
# switch triggers at gy 404, so at Y = 329.
# Since 2026-12-19 the pen module sits 3 mm further forward (thicker carriage
# plate, ADR 0028), so the front limit is gy 78 = Y 3 to keep the pen parts
# where they were at gy 75.
X_SWITCH = 0.0
Y_SWITCH = 329.0
BACKOFF_MM = 3.0                # behind the switches there is only approx. 3 mm of room
X_MIN, X_MAX = 1.0, 395.0       # measured 2026-12-22: 400 mm from the switch to the stop
Y_MIN, Y_MAX = 3.0, 327.0
MAX_MOVE_UNHOMED = 50.0         # before homing only short G91 moves

# --- Speeds (mm/s) ----------------------------------------------------------
# Every microstep is a timer call in MicroPython: 40 microsteps/mm.
# 60 mm/s motor speed is 2400 calls/s per motor. CHECK.
DRAW_MAX = 40.0                 # upper limit for G1 (F in mm/min is capped)
DRAW_DEFAULT = 30.0             # G1 without F
RAPID = 60.0                    # G0
MOTOR_MAX = 80.0                # belt speed per motor
START_V = 20.0                  # start and end speed of every move
ACCELERATION = 400.0            # mm/s^2
RAMP_SEGMENT_MM = 2.0           # length of the steps in the ramp

# --- Homing -----------------------------------------------------------------
HOMING_FAST = 15.0              # mm/s
HOMING_STEP_FAST = 0.5          # mm per check step
HOMING_SLOW = 1.0
HOMING_STEP_SLOW = 0.025        # one microstep
HOMING_MAX_MM = 470.0           # after this the switch is considered faulty

# --- Pen (servo MG90S) ------------------------------------------------------
PEN_UP_US = 1300                # CHECK: set the end positions on the build
PEN_DOWN_US = 1700
PEN_DELAY_MS = 250
Z_THRESHOLD = 2.5               # Z > 2.5 means pen up (Z5 up, Z0 down)

# --- File mode --------------------------------------------------------------
DRAWING_FILE = "drawing.gcode"  # button A draws this file from the Yukon
