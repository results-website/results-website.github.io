from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool A using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.hold(10)
    left.translate([6e-05, -0.00018, 0.00016], [-18.96201, 8.79479, -2.26975], 9)
    left.translate([1e-05, 0.0001, 5e-05], [18.61993, -7.59622, 1.05137], 9)
    left.hold(10)
    left.close_at(0)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.lift(0.07572, [-0.0101, 0.02503], [-52.59993, 21.47472, -2.73271], 10)
    right.translate([0.01385, 0.00491, 0.01969], [-15.19201, 7.70535, -4.55355], 9)
    right.translate([-0.00114, -0.00603, -0.00635], [9.02129, 0.40013, 3.83577], 9)
    right.turn([31.39216, -11.56527, 5.06516], [0.0068, -0.03722, -0.02624], 10)
    right.close_at(7)
    right.open_at(15)
    right.close_at(20)

    run_together({'left': left, 'right': right}, 39, step=advance_frame)

def variant_2(start):
    """Pool B using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([10.71888, 22.81979, 16.89629], [0.0001, 0.0326, -0.00206], 19)
    right.translate([0.00105, -0.00281, -0.00295], [-4.90211, -6.96969, -5.80517], 19)
    right.hold(20)
    right.lower(0.08379, [0.03195, -0.03585], [22.07691, -5.90259, -23.33475], 19)
    right.open_at(2)
    right.close_at(10)
    right.open_at(39)
    right.close_at(45)

    run_together({'right': right}, 78, step=advance_frame)

def variant_3(start):
    """Pool C using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.hold(16)
    left.hold(16)
    left.hold(17)
    left.hold(16)
    left.open_at(17)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.stroke([-0.00045, 0.06841, 0.0081], [-68.29305, 39.75128, 2.97132], 10)
    right.stroke([-0.0024, -0.04591, 0.01306], [34.34664, -19.52303, 4.55294], 6)
    right.turn([7.54636, -27.33709, -10.82981], [0.01269, 0.02294, -0.0438], 16)
    right.translate([-0.00661, -0.00238, 0.01424], [-11.5772, -2.55328, -1.4753], 17)
    right.translate([0.00352, -0.0027, -0.00585], [9.46493, 6.29374, 0.33479], 16)
    right.close_at(0)
    right.open_at(55)

    run_together({'left': left, 'right': right}, 66, step=advance_frame)

def variant_4(start):
    """Pool D using 4 phases."""


    left = ArmPlan(goto_pose, open_gripper, close_gripper)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.lift(0.08615, [-0.05525, -0.0691], [35.51308, -27.87733, -17.13203], 22)
    left.translate([-0.01296, -0.02485, -0.01897], [-6.00986, -0.9851, 5.08778], 21)
    left.hold(21)
    left.hold(22)
    left.open_at(2)
    left.close_at(30)

    run_together({'left': left}, 87, step=advance_frame)
