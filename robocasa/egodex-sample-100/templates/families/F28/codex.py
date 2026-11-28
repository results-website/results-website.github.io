from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool A using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([28.82607, 9.4498, 4.92786], [0.00425, -0.00879, 0.00126], 75)
    right.lift(0.06187, [-0.01495, 0.05181], [-21.75634, -28.85425, -4.10268], 75)
    right.stroke([0.01942, 0.0504, -0.0011], [-43.11563, -5.62434, -3.5755], 9)
    right.stroke([0.01028, -0.08455, -0.0548], [38.17208, 26.45909, -11.41737], 65)
    right.hold(75)
    right.close_at(0)

    run_together({'right': right}, 300, step=advance_frame)

def variant_2(start):
    """Pool BD using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([-0.01187, -0.00883, -0.01964], [1.80321, -2.51016, -0.30388], 37)
    right.translate([-0.02326, -0.03495, -0.02282], [8.08726, 5.93509, -5.00955], 38)
    right.translate([-0.01229, -0.03984, -0.01917], [13.01831, 1.02105, -10.59033], 37)
    right.translate([-0.02968, -0.02334, -0.014], [0.90448, -2.41749, -9.00202], 38)
    right.turn([-26.8619, 10.13284, -3.82598], [0.02472, -0.02109, -0.0007], 37)
    right.turn([16.0991, -0.31094, 27.27662], [-0.00953, 0.04076, -0.0026], 37)
    right.hold(38)
    right.hold(37)
    right.close_at(1)

    run_together({'right': right}, 300, step=advance_frame)

def variant_3(start):
    """Pool C using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.20246, 0.18757, 0.13372], [9.53778, 22.52821, -21.86022], 126)
    right.stroke([-0.21717, -0.06965, -0.12901], [-0.20391, -12.53631, 38.73326], 63)
    right.stroke([0.23038, 0.11105, 0.09023], [-7.52266, 4.94634, -31.75113], 63)
    right.translate([-0.13986, -0.07702, -0.11626], [14.71196, 22.94563, 33.74163], 126)
    right.translate([-0.02639, -0.26329, -0.00352], [-6.78118, -3.53291, -61.21294], 126)
    right.translate([0.01214, 0.00187, 0.00101], [5.32628, 1.77741, 19.50327], 125)
    right.translate([-0.05524, 0.14668, 0.02882], [-37.99199, -0.83234, 34.30964], 126)
    right.stroke([0.03062, 0.1269, -0.0293], [41.43282, 17.58641, -7.81651], 32)
    right.stroke([0.007, -0.25961, -0.00394], [-4.72703, -6.55435, -37.59707], 94)
    right.turn([-24.11356, -25.39747, 10.41074], [-0.02179, 0.0458, 0.02332], 126)
    right.close_at(0)

    run_together({'right': right}, 1008, step=advance_frame)
