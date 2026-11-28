from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.turn([97.4965, -83.62999, 30.07636], [0.00841, 0.01516, 0.04251], 75)
    left.turn([35.26362, -30.80026, 6.66559], [-0.02369, -0.00588, -0.00917], 75)
    left.translate([-0.01014, -0.00537, 0.01038], [4.35542, -0.04325, 2.2966], 74)
    left.stroke([-0.01958, 0.01966, 0.03164], [3.35889, -24.04106, 13.29987], 38)
    left.stroke([0.00999, -0.01866, -0.04323], [-114.66686, 87.18919, -37.787], 37)
    left.open_at(13)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.stroke([0.01594, 0.0292, 0.02207], [-9.42913, 5.8601, 3.20783], 38)
    right.stroke([-0.03077, -0.00029, -0.03905], [24.81832, -15.94437, 10.07934], 37)
    right.translate([-0.01703, -0.03664, -0.0205], [3.16815, 10.4834, -3.49228], 75)
    right.lift(0.06362, [-0.01734, 0.02382], [-11.33552, 10.4772, 8.49469], 74)
    right.translate([-0.01054, -0.02374, -0.02094], [5.72994, -8.94071, -1.30384], 75)
    right.close_at(13)

    run_together({'left': left, 'right': right}, 300, step=advance_frame)

def variant_2(start):
    """Pool CD using 2 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.hold(98)
    left.translate([-0.11285, 0.0938, 0.02268], [22.87383, 9.47068, -5.13453], 98)
    left.close_at(8)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.01426, -0.01706, 0.00162], [3.61539, 0.08179, 9.21737], 98)
    right.translate([-0.04722, -0.07774, -0.03209], [43.37892, 3.99259, 8.55713], 98)
    right.close_at(176)

    run_together({'left': left, 'right': right}, 197, step=advance_frame)
