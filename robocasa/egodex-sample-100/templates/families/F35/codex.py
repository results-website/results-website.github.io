from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.hold(9)
    right.lift(0.04014, [-0.01392, 0.00052], [-3.93451, -9.533, 1.45377], 8)
    right.lift(0.08852, [-0.01974, 0.07253], [-22.77726, -4.09135, 17.97519], 9)
    right.lower(0.06127, [-0.00737, 0.04744], [-29.3178, 25.45405, 7.6978], 8)
    right.lift(0.0467, [0.0055, 0.00383], [2.52138, -9.22372, 3.37655], 9)
    right.lift(0.0767, [0.04461, -0.00266], [11.99795, -8.30093, -11.27085], 9)
    right.lower(0.05846, [0.04278, 0.00449], [-0.18038, 7.34705, -5.61797], 8)
    right.translate([-0.03191, -0.02643, 0.01061], [-0.4177, -8.64038, -0.87489], 9)
    right.close_at(0)

    run_together({'right': right}, 70, step=advance_frame)

def variant_2(start):
    """Pool CD using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.hold(7)
    right.lift(0.0769, [0.02449, 0.02568], [-17.74651, -3.13591, 3.98175], 7)
    right.translate([0.02808, 0.05553, 0.01858], [-19.6363, 5.05898, 8.25079], 7)
    right.lower(0.03146, [0.0179, 0.0224], [-10.78772, 5.00333, 0.96163], 7)
    right.lift(0.03798, [0.03183, 0.00743], [4.64339, -4.62565, -5.25702], 6)
    right.translate([0.01806, -0.02485, -0.01206], [0.41462, -2.76402, -8.7481], 7)
    right.translate([-0.02627, -0.03514, -0.00261], [5.4118, -0.67856, -0.77965], 7)
    right.translate([-0.06206, -0.02427, -0.01165], [4.35589, -3.26604, 4.08326], 7)
    right.open_at(2)
    right.close_at(23)

    run_together({'right': right}, 56, step=advance_frame)
