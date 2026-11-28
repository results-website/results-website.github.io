from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([23.97175, 8.02682, -6.60413], [-0.03366, -0.04894, -0.03916], 75)
    right.stroke([-0.01552, -0.02774, -0.02154], [3.92185, 5.9251, -0.52422], 66)
    right.stroke([-0.008, 0.02768, 0.02979], [-21.4862, -14.36807, 6.03265], 9)
    right.lower(0.02883, [0.0145, -0.01746], [-3.71428, 11.5591, -2.84513], 74)
    right.hold(75)
    right.close_at(1)

    run_together({'right': right}, 300, step=advance_frame)

def variant_2(start):
    """Pool CD using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.10148, 0.09458, 0.06523], [4.67024, 11.24114, -9.938], 82)
    right.stroke([-0.10836, -0.0348, -0.0651], [-0.93843, -5.53789, 21.68763], 40)
    right.stroke([0.11538, 0.05547, 0.04466], [-2.75294, 2.18081, -15.86441], 41)
    right.translate([-0.06637, -0.05302, -0.05528], [18.84685, 5.88702, 1.20603], 82)
    right.translate([-0.04268, -0.15434, -0.01509], [7.93077, -2.15187, -40.62762], 81)
    right.turn([-23.66866, 14.41923, 8.97953], [0.03104, -0.01991, 0.0002], 82)
    right.translate([-0.03704, 0.11423, 0.01229], [-3.7498, 1.26403, 40.44131], 82)
    right.stroke([0.01522, 0.06373, -0.01479], [19.43356, 7.61495, 1.75926], 20)
    right.stroke([0.00295, -0.12923, -0.00162], [-1.02074, -5.01143, -19.34936], 61)
    right.translate([-0.01117, 0.0229, 0.01178], [-11.00495, -13.86733, 3.75858], 82)
    right.close_at(0)

    run_together({'right': right}, 654, step=advance_frame)
