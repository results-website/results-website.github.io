from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool A using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([-31.01506, 35.86061, 16.24412], [-0.00533, 0.02766, 0.02052], 60)
    right.translate([8e-05, 0.02831, -0.01191], [-21.83933, -8.74378, -2.04557], 60)
    right.hold(59)
    right.turn([28.31769, 7.39486, 10.7924], [-0.00053, 0.02055, -0.02441], 60)
    right.translate([-0.0016, 0.00797, -0.00927], [-0.15457, -6.68427, 0.99658], 60)
    right.turn([-24.94581, -0.30446, -2.64781], [-9e-05, 0.04489, 0.04113], 59)
    right.translate([0.00437, -0.16978, -0.00084], [34.88487, 19.00783, -12.36444], 60)
    right.stroke([0.00047, 0.04765, 0.00611], [-22.07985, 1.15884, 3.53222], 30)
    right.stroke([-0.01532, -0.02669, 0.01712], [23.42715, -32.2787, -3.86971], 30)
    right.close_at(0)
    right.open_at(418)

    run_together({'right': right}, 479, step=advance_frame)

def variant_2(start):
    """Pool BC using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([-40.13388, 43.44422, 6.95416], [0.02408, 0.06008, -0.0291], 26)
    right.translate([-0.00759, -0.04022, -0.00589], [9.68485, -7.03983, -4.03483], 25)
    right.translate([0.01021, 0.06403, -0.01267], [-9.64343, -3.63147, 4.47155], 26)
    right.translate([-0.03815, -0.06431, -0.01815], [22.18125, -0.06174, 2.70488], 25)
    right.translate([-0.00821, 0.01994, -0.00383], [-18.76716, -9.04296, 2.0746], 26)
    right.translate([-0.01221, -0.00307, -0.01344], [2.43177, -3.89404, -3.21416], 26)
    right.lift(0.06122, [0.04606, -0.00678], [34.42263, 8.98066, -5.43086], 25)
    right.turn([-32.64668, -3.98606, 4.01268], [-0.00662, 0.02132, -0.03683], 26)
    right.close_at(7)

    run_together({'right': right}, 206, step=advance_frame)

def variant_3(start):
    """Pool D using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.hold(22)
    left.hold(22)
    left.hold(23)
    left.translate([0.00082, 0.0004, -0.00068], [1.64153, -2.28368, -9.42925], 22)
    left.translate([0.00154, -3e-05, 0.00221], [14.47058, 1.18468, -6.25468], 22)
    left.hold(23)
    left.hold(22)
    left.hold(22)
    left.close_at(0)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.07603, 0.14307, 0.12991], [-28.98545, 11.43462, 23.12155], 22)
    right.translate([0.08702, 0.17115, -0.03132], [-24.27091, 33.94694, 0.71644], 22)
    right.translate([-0.01256, -0.14118, 0.0259], [6.5407, 11.51575, -13.22396], 23)
    right.turn([0.37319, -26.63793, 7.19429], [-0.04753, -0.01648, -0.02304], 22)
    right.translate([-0.09204, 0.02527, 1e-05], [-10.502, 21.5312, 10.27528], 22)
    right.lift(0.03738, [0.02122, 0.00327], [6.08757, 2.99929, -6.71883], 23)
    right.translate([0.12424, 0.10445, -0.03596], [9.3698, -10.95581, -6.82094], 22)
    right.translate([-0.15513, -0.16688, -0.034], [14.95186, -16.48349, -8.45113], 22)
    right.close_at(21)

    run_together({'left': left, 'right': right}, 179, step=advance_frame)
