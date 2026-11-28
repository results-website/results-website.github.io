from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([0.03545, -0.14851, 0.03484], [-2.51841, -15.4174, -24.1986], 126)
    left.translate([0.04752, 0.10794, -0.03669], [-14.38671, 11.68963, 32.22878], 126)
    left.translate([0.00063, -0.00735, 0.00303], [5.50522, 1.05494, -4.36823], 127)
    left.stroke([-0.06786, -0.07124, 0.04787], [10.46236, -6.05543, -27.91621], 47)
    left.stroke([-0.00263, 0.16795, -0.06141], [-6.97531, 3.74423, 37.68146], 79)
    left.open_at(66)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.14947, 0.11294, 0.12484], [-28.75976, 8.66563, 20.33707], 126)
    right.stroke([0.04023, -0.02941, -0.07459], [4.96459, 6.06751, -18.40649], 32)
    right.stroke([-0.04153, 0.08902, 0.07735], [16.78919, -3.33508, 16.9917], 94)
    right.stroke([-0.13528, -0.08722, 0.01089], [-6.97254, -42.10174, 4.35305], 48)
    right.stroke([0.04288, 0.00852, -0.0621], [-5.61304, 34.42993, -5.54429], 79)
    right.stroke([0.1013, 0.10933, 0.02721], [-12.00156, 21.93853, 3.08908], 16)
    right.stroke([-0.1503, -0.25399, -0.11768], [50.58798, -28.27604, -51.06053], 110)
    right.open_at(27)
    right.close_at(91)
    right.open_at(143)
    right.close_at(263)
    right.open_at(433)
    right.close_at(481)

    run_together({'left': left, 'right': right}, 506, step=advance_frame)

def variant_2(start):
    """Pool CD using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.stroke([0.01014, -0.18097, 0.01208], [18.27802, -0.31891, -21.66775], 18)
    left.stroke([-0.01482, 0.05986, 0.01725], [-20.93295, 4.86865, -13.03531], 19)
    left.stroke([-0.04336, -0.01008, -0.01742], [10.08632, -5.12438, 1.41295], 18)
    left.stroke([0.06441, 0.07847, -0.01459], [6.48317, 2.05192, 21.21282], 19)
    left.stroke([-0.05984, -0.05964, 0.03417], [-17.26747, -11.88547, -21.21919], 28)
    left.stroke([0.00513, 0.0328, -0.03136], [16.53105, 8.30944, 4.58747], 9)
    left.translate([0.04141, 0.03913, -0.01184], [-10.59663, -0.97645, 20.79103], 37)
    left.translate([0.00842, 0.0078, 0.00109], [-5.92303, 4.54751, -1.38073], 38)
    left.translate([-0.01113, -0.00412, -0.00015], [0.80015, 1.89528, -1.24889], 37)
    left.translate([-0.04792, -0.03953, 0.04093], [2.78914, 0.72372, -20.66479], 37)
    left.translate([0.0509, 0.04362, -0.03492], [-18.32984, -13.64333, 26.60963], 37)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.15076, 0.1207, 0.0415], [-32.13704, 20.75265, 12.34051], 37)
    right.translate([0.14582, -0.13017, -0.02295], [-3.11501, 13.20016, -24.27667], 37)
    right.stroke([-0.12786, 0.09731, 0.02742], [-3.17015, 18.11017, 39.5179], 9)
    right.stroke([0.01196, -0.05255, 0.01802], [31.4604, -13.39865, -30.59147], 28)
    right.stroke([-0.16934, 0.01625, 0.06846], [1.35954, -83.49364, -5.89484], 28)
    right.stroke([0.04785, 0.002, -0.0341], [-8.81761, 62.717, 8.6272], 9)
    right.translate([-0.09543, -0.00998, -0.04165], [-20.23341, 21.25966, -0.61822], 38)
    right.translate([0.05974, 0.07798, -0.02613], [-3.12513, -5.1441, 2.63243], 37)
    right.translate([0.06878, 0.07098, 0.03046], [0.81865, -24.5765, -13.27726], 37)
    right.lower(0.07778, [0.01824, -0.02709], [4.4242, 15.55582, -7.30857], 37)
    right.close_at(126)
    right.open_at(167)

    run_together({'left': left, 'right': right}, 298, step=advance_frame)
