from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool A using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.turn([-6.17853, 56.38849, -17.85694], [-0.02768, 0.02596, 0.05889], 15)
    right.translate([0.00074, 0.00877, -0.00706], [-11.35465, 6.5913, -3.42312], 15)
    right.translate([0.00049, 0.00212, -0.00155], [-5.04082, -0.6714, 3.39262], 15)
    right.turn([21.73422, -12.54275, 1.79503], [0.0138, -0.03121, -0.00893], 15)
    right.lower(0.0348, [0.01155, -0.00073], [7.68493, -18.58656, -1.53897], 14)
    right.translate([0.01187, 0.04838, -0.01504], [3.97981, -4.12408, -0.57079], 15)
    right.turn([-8.35466, 25.47222, -3.27865], [0.00379, 0.03611, 0.05853], 15)
    right.lower(0.0712, [-0.02892, -0.05424], [1.89628, -42.57226, 3.08047], 15)
    right.close_at(0)

    run_together({'right': right}, 120, step=advance_frame)

def variant_2(start):
    """Pool B using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.01121, 0.07931, -0.0336], [1.22504, 9.1228, 29.66303], 63)
    right.translate([-0.01472, -0.05688, 0.04522], [-6.42279, 13.40611, -11.36125], 63)
    right.lower(0.02857, [-0.00326, 0.0207], [11.32067, -8.3504, 10.12653], 63)
    right.lift(0.02692, [-0.00399, -0.01967], [-12.51164, 10.45558, -10.60812], 63)
    right.translate([-0.06585, 0.06381, -0.02463], [-12.45718, -25.6047, -16.23313], 63)
    right.translate([0.00586, -0.0086, 0.00746], [4.78122, 5.60062, 2.12751], 63)
    right.translate([0.08173, -0.06437, -0.02208], [18.79445, -1.62703, 13.5406], 63)
    right.translate([0.00482, -0.01391, -0.00319], [9.06357, -15.4987, 1.07268], 63)
    right.close_at(0)

    run_together({'right': right}, 505, step=advance_frame)

def variant_3(start):
    """Pool CD using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([-0.01685, 0.1014, -0.03212], [-13.27922, 10.15475, 18.66803], 31)
    right.translate([0.01569, -0.05581, 0.02056], [-3.57608, 13.14003, -17.25732], 30)
    right.hold(31)
    right.translate([-0.00194, -0.01307, 0.01394], [0.33407, -2.80327, -5.96676], 30)
    right.translate([0.00484, -0.01786, -0.00247], [-9.96491, 15.79143, -15.05159], 31)
    right.translate([-0.00429, 0.0195, -0.00554], [6.14866, -14.83481, 11.32374], 31)
    right.lower(0.02202, [-0.00548, 0.02183], [4.8168, -3.4605, 11.84051], 30)
    right.turn([34.12245, -31.36969, -0.33494], [0.00421, 0.03537, -0.04561], 31)
    right.close_at(0)

    run_together({'right': right}, 246, step=advance_frame)
