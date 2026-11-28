from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.stroke([0.10424, 0.09758, 0.01898], [-47.68731, 13.90895, -41.71758], 19)
    right.stroke([-0.10054, -0.03478, -0.02441], [-25.93504, 3.7371, 39.87989], 136)
    right.turn([81.05375, 26.88714, -3.16583], [0.02123, -0.02197, -0.04887], 155)
    right.translate([0.00013, 0.05632, 0.04146], [-10.91889, -5.45939, 7.28823], 156)
    right.stroke([0.01484, 0.00984, -0.03244], [4.57698, -1.79762, -2.84159], 136)
    right.stroke([-0.07489, -0.06041, 0.08073], [16.70247, -14.68475, -7.58592], 19)
    right.open_at(3)
    right.close_at(89)

    run_together({'right': right}, 622, step=advance_frame)

def variant_2(start):
    """Pool CD using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.stroke([0.09961, 0.17821, 0.04796], [-16.27715, -6.65405, -14.21642], 19)
    right.stroke([0.00857, -0.12412, -0.08206], [-1.31119, 18.36061, 13.99306], 133)
    right.turn([24.41223, 2.88172, 1.66196], [0.00621, 0.00732, 0.00479], 152)
    right.stroke([-0.07947, 0.08869, 0.02716], [-38.70076, -18.40634, 5.85279], 76)
    right.stroke([0.05569, -0.08198, -0.01529], [38.37723, 8.42815, -17.5861], 76)
    right.translate([-0.0094, -0.03184, 0.02694], [19.72523, -5.69586, -7.0879], 152)
    right.open_at(1)
    right.close_at(76)

    run_together({'right': right}, 609, step=advance_frame)
