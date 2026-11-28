from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([-0.00813, -0.10224, 0.02662], [-3.69277, 12.16129, -3.42579], 75)
    right.translate([-0.00208, 0.07835, -0.00883], [-18.84722, -6.86078, -8.63087], 75)
    right.stroke([0.04856, -0.04504, 0.0163], [-8.49084, 2.61613, -0.48562], 18)
    right.stroke([-0.03785, 0.00955, -0.03643], [7.96464, -11.69005, -9.70096], 56)
    right.turn([8.78232, -2.04739, 27.64554], [-0.04457, 0.04484, -0.00057], 75)
    right.close_at(0)

    run_together({'right': right}, 300, step=advance_frame)

def variant_2(start):
    """Pool CD using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.14961, -0.0565, -0.04856], [1.5344, 32.63571, -32.31069], 244)
    right.translate([0.12221, 0.10859, -0.01149], [12.1222, -6.67315, 0.07707], 244)
    right.translate([-0.14424, 0.00888, 0.02768], [-29.94555, 3.6722, -9.97044], 244)
    right.turn([5.66838, -19.74067, 23.73611], [-0.0404, -0.01138, -0.02784], 244)
    right.translate([0.08682, 0.00273, 0.02713], [-1.92283, 4.16174, 6.00257], 243)
    right.stroke([-0.00871, -0.11541, 0.00647], [7.96471, 5.70998, -9.1448], 61)
    right.stroke([-0.00771, 0.13533, -0.05248], [-1.36555, -16.34268, 15.98526], 183)
    right.stroke([0.0594, -0.10662, 0.02662], [35.8124, 29.68157, -22.05031], 122)
    right.stroke([-0.04313, 0.0866, 0.01372], [-39.92926, -18.33108, 11.85397], 122)
    right.stroke([0.04359, 0.00206, -4e-05], [3.52133, 17.98643, 1.59454], 61)
    right.stroke([-0.12736, -0.10714, -0.0565], [11.60172, -0.60612, 2.16869], 183)
    right.close_at(38)
    right.open_at(1948)

    run_together({'right': right}, 1952, step=advance_frame)
