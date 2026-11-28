from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool A using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([-0.02465, 0.11173, 0.06582], [-52.10534, -19.40179, -35.73235], 75)
    right.stroke([0.02765, -0.18304, -0.08517], [-4.98214, 49.45285, -17.46355], 18)
    right.stroke([-0.04554, 0.23757, 0.04552], [-49.84276, -25.11255, 65.45909], 56)
    right.lower(0.06188, [0.01518, -0.06687], [80.37801, 38.79474, -11.67633], 75)
    right.turn([21.49303, 13.24209, 7.90912], [0.0069, 1e-05, -0.00513], 74)
    right.translate([0.03645, -0.13703, 0.01457], [-42.72389, 19.80417, -35.14], 75)
    right.translate([-0.04292, 0.19878, 0.03982], [37.69672, -11.00618, 45.72166], 75)
    right.lower(0.04293, [0.01778, 0.01823], [-1.53556, -6.13706, -12.3219], 74)
    right.lift(0.07966, [-0.02514, -0.06002], [15.28238, -25.50355, -9.38992], 75)
    right.open_at(5)
    right.close_at(79)

    run_together({'right': right}, 598, step=advance_frame)

def variant_2(start):
    """Pool BD using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.stroke([0.10504, 0.14799, 0.00651], [-16.63348, 5.75086, -15.63595], 21)
    right.stroke([-0.04045, -0.13841, -0.00712], [4.15875, -15.1915, 2.78564], 62)
    right.stroke([-0.00885, 0.05421, -0.05362], [-17.10031, 28.49523, 19.31696], 41)
    right.stroke([0.00526, -0.10828, 0.01331], [-1.32626, 4.08618, -15.48845], 41)
    right.turn([41.85053, 9.71692, 1.34508], [-0.00993, 0.00525, 0.01394], 83)
    right.lower(0.03078, [0.02017, 0.00773], [-0.95345, -5.31762, -6.24066], 82)
    right.translate([-0.02721, 0.16782, 0.02556], [-42.4418, -28.31424, 17.13714], 83)
    right.translate([0.0402, -0.14082, -0.00455], [31.60289, 9.7766, -28.32957], 83)
    right.lower(0.02919, [0.01006, 0.00999], [15.84812, 8.45265, 5.93354], 82)
    right.translate([-0.06801, -0.0472, 0.06942], [17.45638, -14.36038, -9.64139], 83)
    right.open_at(1)
    right.close_at(90)
    right.open_at(378)
    right.close_at(399)

    run_together({'right': right}, 662, step=advance_frame)

def variant_3(start):
    """Pool C using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.stroke([0.11499, 0.25372, 0.08004], [-15.49552, -15.52204, -4.85878], 17)
    right.stroke([0.02492, -0.05906, -0.04028], [7.85357, -6.5947, 19.35787], 50)
    right.stroke([-0.092, 0.09313, -0.04426], [-37.8292, 2.11662, -1.38034], 17)
    right.stroke([0.09638, -0.13129, -0.01892], [29.70943, 11.79373, -15.53196], 51)
    right.turn([24.13763, 18.35921, 16.61541], [0.01949, -0.00859, 0.02385], 67)
    right.translate([-0.00717, 0.02018, -0.01132], [-2.57648, -10.83665, -16.63631], 68)
    right.stroke([-0.08616, 0.18874, -0.0009], [-67.30189, -26.43728, -5.34565], 50)
    right.stroke([-0.02866, -0.17653, 0.04784], [34.2548, 21.41039, 9.28192], 17)
    right.turn([36.88891, 14.11792, -3.66265], [0.04801, -0.0019, -0.03668], 67)
    right.translate([0.01279, -0.00504, -0.01611], [-3.75458, 3.54693, 6.81428], 68)
    right.lift(0.0494, [-0.02843, -0.04356], [7.64907, -8.9449, -17.08448], 67)
    right.open_at(2)
    right.close_at(71)

    run_together({'right': right}, 540, step=advance_frame)
