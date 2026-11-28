from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.turn([-20.33808, 20.10125, -8.69161], [0.00507, -0.01266, -0.03103], 49)
    left.translate([-0.00845, -0.01132, 0.0129], [2.90771, -3.03624, 2.35146], 49)
    left.turn([27.59487, -9.47117, -6.49681], [0.04458, -0.00866, 0.05166], 50)
    left.translate([-0.04083, 0.0527, -0.0381], [-2.52791, 1.47149, 12.79314], 49)
    left.close_at(0)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.stroke([0.04765, 0.0652, 0.21716], [-17.5529, -9.30141, 19.61587], 31)
    right.stroke([0.04507, -0.01541, -0.0551], [10.40933, 36.27079, -2.56398], 18)
    right.lower(0.07464, [-0.01544, 0.04881], [45.07825, -10.07626, -20.72167], 49)
    right.lift(0.1168, [-0.03733, -0.0381], [-21.54782, -14.00438, 5.73475], 50)
    right.lower(0.17322, [-0.01972, -0.08231], [-26.64319, -9.8948, -22.57736], 49)

    run_together({'left': left, 'right': right}, 198, step=advance_frame)

def variant_2(start):
    """Pool CD using 4 phases."""


    left = ArmPlan(goto_pose, open_gripper, close_gripper)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.stroke([-0.04338, -0.00605, 0.00127], [2.17807, 8.00508, 9.84632], 20)
    left.stroke([0.05392, -0.00147, 0.00082], [-5.99808, -9.05646, -0.29894], 19)
    left.lift(0.08512, [0.01892, -0.03894], [22.63773, -10.14111, -7.90333], 39)
    left.stroke([0.07329, 0.04036, -0.03075], [2.7492, -1.27167, 12.56808], 30)
    left.stroke([-0.04622, -0.01831, 0.02416], [-14.35636, 1.20469, -3.97023], 10)
    left.translate([-0.07578, 0.05687, -0.07346], [-9.07819, 24.32829, 11.33717], 39)
    left.close_at(0)
    left.open_at(15)

    run_together({'left': left}, 158, step=advance_frame)
