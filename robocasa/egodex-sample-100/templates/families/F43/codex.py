from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool A using 8 phases."""


    left = ArmPlan(goto_pose, open_gripper, close_gripper)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([0.00142, -0.13653, -0.09214], [47.23495, 34.26403, -8.58578], 50)
    left.translate([0.04662, 0.1029, 0.02408], [-51.1997, 20.0171, 0.62366], 50)
    left.turn([1.51653, 7.93211, 25.36217], [0.00616, -0.04384, -0.01702], 50)
    left.translate([-0.00158, -0.00616, -0.00239], [-7.48194, -2.8228, 12.08409], 50)
    left.translate([0.00031, -0.00021, -0.00439], [1.96096, -0.57646, -8.29026], 50)
    left.stroke([-0.03154, -0.01825, 0.04653], [38.80593, 3.29833, -40.18866], 25)
    left.stroke([0.00718, -0.0167, -0.04555], [5.16014, -16.80108, 0.35816], 25)
    left.stroke([-0.02887, -0.01554, 0.01469], [16.68774, -34.18995, -12.09396], 25)
    left.stroke([0.03038, 0.02532, -0.00186], [-42.8663, 50.18003, -1.49955], 25)
    left.translate([0.00405, 0.0014, -0.01819], [22.05052, -4.31489, -3.46072], 50)
    left.open_at(3)
    left.close_at(33)
    left.open_at(80)
    left.close_at(95)

    run_together({'left': left}, 401, step=advance_frame)

def variant_2(start):
    """Pool B using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([-0.00164, 0.08736, -0.02381], [-5.4304, 27.33964, 8.49658], 76)
    right.turn([4.45832, -33.9259, -12.17152], [0.03116, 0.02531, -0.03065], 76)
    right.turn([25.65978, 9.94254, 1.45866], [0.00734, -0.01575, 0.00512], 76)
    right.translate([-0.09125, -0.07969, -0.05937], [-41.09071, 9.65127, 1.60831], 76)
    right.open_at(5)
    right.close_at(10)

    run_together({'right': right}, 305, step=advance_frame)

def variant_3(start):
    """Pool C using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.lower(0.09238, [0.01062, 0.10328], [-51.43851, 44.94713, 12.1343], 40)
    right.translate([-0.02134, -0.1325, -0.03792], [50.1787, 12.59364, -21.72406], 41)
    right.translate([0.08964, 0.0967, 0.09828], [7.40556, -11.99511, -14.47495], 40)
    right.translate([0.00568, 0.00248, -0.01366], [5.89855, -6.50272, -12.81339], 41)
    right.stroke([-0.00953, -0.03418, 0.01994], [2.16327, -1.35992, 9.10074], 20)
    right.stroke([0.0182, 0.03876, -0.04652], [-6.23627, -17.19601, 3.3339], 20)
    right.translate([-0.00263, 0.03099, -0.00826], [-4.20126, -1.51923, -9.14577], 40)
    right.translate([0.00597, -0.05199, 0.00368], [6.58666, 6.78899, 4.41343], 41)
    right.translate([-0.09201, 0.04034, 0.03495], [-56.84254, 36.41595, 30.71191], 40)
    right.open_at(2)
    right.close_at(12)

    run_together({'right': right}, 324, step=advance_frame)

def variant_4(start):
    """Pool D using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.lower(0.08754, [0.04441, 0.07686], [-22.08481, 54.17537, 8.77496], 42)
    right.turn([29.34451, 4.32289, -9.94758], [0.03458, -0.06006, 0.01342], 43)
    right.translate([0.07954, -0.02611, 0.00854], [-17.8186, -26.98369, -21.1593], 43)
    right.translate([0.00346, -0.0025, -0.01439], [-0.84112, -15.48561, 3.65677], 42)
    right.translate([-0.00381, -0.00158, 0.00882], [4.03379, -3.16473, 3.71882], 42)
    right.translate([0.00459, 0.04798, -0.01781], [-7.59522, -1.62676, -6.07273], 43)
    right.translate([-0.16245, 0.07844, -0.01887], [-48.80158, 31.59088, -1.67015], 43)
    right.lift(0.0848, [0.00537, -0.08479], [49.80388, -22.21819, 10.53259], 42)
    right.open_at(2)
    right.close_at(23)
    right.open_at(331)

    run_together({'right': right}, 341, step=advance_frame)
