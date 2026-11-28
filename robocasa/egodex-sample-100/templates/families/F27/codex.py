from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool ABD using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([-19.58531, 16.8632, 10.05357], [-0.00367, 0.00378, 0.00671], 22)
    right.translate([-0.02028, 0.04288, 0.00272], [-9.97644, -7.0746, 11.65614], 23)
    right.translate([0.01326, -0.04233, 0.00013], [0.01097, 8.46933, -15.98054], 23)
    right.translate([0.00372, -0.00059, -0.00682], [13.84738, -2.87683, -9.71901], 22)
    right.close_at(0)

    run_together({'right': right}, 91, step=advance_frame)

def variant_2(start):
    """Pool C using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([-6.80717, 35.37299, -30.67648], [0.03034, -0.05244, 0.02053], 9)
    right.turn([20.83887, -15.16083, -8.35932], [0.03158, -0.01537, 0.01156], 9)
    right.translate([0.03706, 0.06902, 0.00401], [22.66104, -10.29004, 12.75191], 9)
    right.turn([-42.66953, 25.18916, 24.42882], [-0.00777, 0.00443, 0.01904], 9)
    right.turn([34.59194, 10.13074, 14.29999], [0.01038, -0.01245, -0.00355], 8)
    right.translate([-0.01176, 0.08198, -0.00343], [-42.46789, -22.8417, -10.33315], 9)
    right.turn([27.38923, 22.38181, 12.42259], [-0.01407, 0.05045, -0.00587], 9)
    right.translate([0.0175, -0.07809, 0.00718], [32.58832, -4.59022, -34.5402], 9)
    right.close_at(24)
    right.open_at(34)
    right.close_at(42)

    run_together({'right': right}, 72, step=advance_frame)
