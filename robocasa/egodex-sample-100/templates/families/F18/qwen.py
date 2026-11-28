from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    left = ArmPlan(goto_pose, open_gripper, close_gripper)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([-0.01388, -0.02506, 0.01505], [2.21815, -5.10047, -8.38083], 358)
    left.translate([0.02212, -0.07689, -0.00302], [-17.26185, 3.58188, -25.39623], 358)
    left.turn([-8.42634, 3.92844, 24.33552], [-0.00964, 0.02492, 0.0137], 359)
    left.turn([27.82768, 4.71518, 12.30456], [0.02001, 0.05102, -0.02432], 358)
    left.open_at(14)

    run_together({'left': left}, 1434, step=advance_frame)

def variant_2(start):
    """Pool CD using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.stroke([-0.04146, 0.10532, 0.0388], [-33.58051, -19.0627, 15.64458], 182)
    right.stroke([0.041, -0.08226, -0.00672], [18.62828, 30.53577, -4.43083], 60)
    right.translate([0.05397, -0.03912, -0.00567], [-19.36525, -9.25648, -6.34799], 242)
    right.translate([-0.04721, 0.04147, 0.00446], [9.60712, 4.86569, 5.32975], 242)
    right.translate([0.03782, -0.01988, -0.01176], [7.38711, -9.28604, -14.78555], 242)
    right.stroke([-0.04326, -0.03327, 0.04776], [-32.87816, 19.77072, 6.63624], 122)
    right.stroke([0.01376, 0.03307, -0.02306], [19.39557, -12.84764, -1.14111], 121)
    right.stroke([-0.00243, -0.06845, -0.0025], [-5.6523, 9.88041, -11.0074], 60)
    right.stroke([0.03936, 0.07524, -0.02904], [14.71656, -14.9721, 0.73369], 182)
    right.stroke([-0.0669, -0.03184, 0.06572], [-27.2432, 24.42373, 10.59111], 121)
    right.stroke([0.07166, 0.01336, -0.06602], [25.70514, -24.5192, -13.04338], 121)
    right.translate([-0.08816, -0.04731, -0.01404], [13.11583, -13.5897, 2.35886], 242)
    right.open_at(22)
    right.close_at(343)

    run_together({'right': right}, 1938, step=advance_frame)
