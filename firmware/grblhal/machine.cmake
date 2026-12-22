# grblHAL settings for the desk pen plotter (BTT SKR Pico V1.0).
#
# build.sh hands this file to CMake (CMAKE_PROJECT_INCLUDE). All values are compile
# time defaults: grblHAL uses them on the first start and after "$RST=$". They can be
# changed later on the running board with $-commands without a new build.
#
# "tested" = checked on the machine with firmware/tools/jog_ui.py (December 2026).

add_compile_definitions(
    # --- Board -------------------------------------------------------------
    OVERRIDE_MY_MACHINE             # ignore grblHAL's my_machine.h
    BOARD_BTT_SKR_PICO_10
    DESK_PEN_PLOTTER                # enables the changes in board-map.patch
    USB_SERIAL_CDC=1
    CONTROL_ENABLE=0                # no reset/hold/start buttons: an open input reads as "pressed"
    PROBE_ENABLE=0
    COOLANT_ENABLE=0

    # --- CoreXY ------------------------------------------------------------
    # grblHAL drives A = X + Y and B = X - Y with DIR low = positive. This machine needs, with
    # DIR high = positive as in jog_ui.py (tested), driver X = -X + Y and driver Y = -X - Y.
    # So grblHAL's A motor must be driver Y and B must be driver X (board-map.patch swaps
    # them), without any inversion.
    COREXY=1
    DEFAULT_DIR_SIGNALS_INVERT_MASK=0                               # $3

    DEFAULT_X_STEPS_PER_MM=80.0f                                    # $100: 200 * 16 / 40 mm
    DEFAULT_Y_STEPS_PER_MM=80.0f                                    # $101
    DEFAULT_X_MAX_RATE=3600.0f                                      # $110, mm/min: 60 mm/s, tested
    DEFAULT_Y_MAX_RATE=3600.0f                                      # $111
    DEFAULT_X_ACCELERATION=100.0f                                   # $120, mm/s^2, tested
    DEFAULT_Y_ACCELERATION=100.0f                                   # $121
    DEFAULT_STEPPER_IDLE_LOCK_TIME=255                              # $1: motors stay on (hold current)

    # --- TMC2209 -----------------------------------------------------------
    DEFAULT_X_CURRENT=770.0f                                        # $140, mA RMS, tested (no fan)
    DEFAULT_Y_CURRENT=770.0f                                        # $141
    TMC_X_HOLD_CURRENT_PCT=50                                       # $200
    TMC_Y_HOLD_CURRENT_PCT=50                                       # $201
    TRINAMIC_DEFAULT_MICROSTEPS=16                                  # $150, $151
    TMC_STEALTHCHOP=1                                               # quiet mode, as in jog_ui.py

    # --- End switches (NC contact to GND: triggered or cable off = high) ----
    DEFAULT_LIMIT_SIGNALS_INVERT_MASK=4                             # $5: only the unused Z input inverted
    DEFAULT_HARD_LIMIT_ENABLE=1                                     # $21
    DEFAULT_SOFT_LIMIT_ENABLE=1                                     # $20

    # --- Homing: Y to the rear first, then X to the left (ADR 0018) ---------
    DEFAULT_HOMING_ENABLE=1                                         # $22
    DEFAULT_HOMING_INIT_LOCK=1                                      # locked until $H after power-up
    DEFAULT_HOMING_FORCE_SET_ORIGIN=1                               # 0/0 = parking position after homing
    DEFAULT_HOMING_DIR_MASK=1                                       # $23: X towards minus
    DEFAULT_HOMING_CYCLE_0=2                                        # $44: Y
    DEFAULT_HOMING_CYCLE_1=1                                        # $45: X
    DEFAULT_HOMING_CYCLE_2=0                                        # $46
    DEFAULT_HOMING_SEEK_RATE=600.0f                                 # $25: 10 mm/s, tested
    DEFAULT_HOMING_FEED_RATE=120.0f                                 # $24: 2 mm/s, tested
    DEFAULT_HOMING_PULLOFF=3.0f                                     # $27, tested

    # --- Travel, counted from the switch -------------------------------------
    # Measured on the machine on 2026-12-22, minus 5 mm margin.
    DEFAULT_X_MAX_TRAVEL=395.0f                                     # $130, measured 400 from switch to stop
    DEFAULT_Y_MAX_TRAVEL=325.0f                                     # $131, measured 330 from switch to stop
    DEFAULT_Z_MAX_TRAVEL=0.0f                                       # $132: there is no Z axis

    # --- Pen servo on gpio29, driven as a "spindle" --------------------------
    # S is the pulse width in microseconds: "M3 S1500" lowers, "M5" lifts.
    # M3/M5 wait until the move before them is finished (M280 does not), and every
    # reset or alarm switches the spindle off and so lifts the pen.
    SPINDLE0_ENABLE=SPINDLE_PWM0_NODIR
    DEFAULT_SPINDLE_PWM_FREQ=50                                     # $33, Hz
    DEFAULT_SPINDLE_RPM_MIN=1000.0f                                 # $31, shortest pulse in us
    DEFAULT_SPINDLE_RPM_MAX=1760.0f                                 # $30, longest pulse in us, the holder hits the servo frame soon after
    DEFAULT_SPINDLE_PWM_MIN_VALUE=5.0f                              # $35: 1000 us of 20000 us
    DEFAULT_SPINDLE_PWM_MAX_VALUE=8.8f                              # $36: 1760 us, must match $30
    DEFAULT_SPINDLE_PWM_OFF_VALUE=8.75f                             # $34: 1750 us = pen up, set on the machine 2026-12-22
)
