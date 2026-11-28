from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool A using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([0.03172, 0.04213, -0.00034], [3.76417, -1.58321, 23.07431], 37)
    left.translate([-0.01106, -0.01202, -0.00234], [-3.05769, 0.2512, -11.40765], 38)
    left.turn([-31.32946, -44.15007, 4.73096], [0.00321, -0.00518, -0.00415], 37)
    left.stroke([-0.01808, -0.04828, -0.00215], [26.61058, 15.30055, -20.08757], 28)
    left.stroke([0.03181, 0.02627, 0.00263], [-1.45415, 18.98487, 20.34273], 10)
    left.translate([-0.02712, -0.0113, 0.00581], [5.93926, 1.87574, -17.5088], 37)
    left.translate([0.02765, 0.0631, 0.01287], [-0.13031, 5.694, 19.48132], 37)
    left.turn([-27.63063, -51.8835, 0.0103], [-0.00803, -0.01849, -0.00341], 38)
    left.stroke([-0.03974, -0.04634, -0.00541], [42.7073, 45.80303, -10.38024], 28)
    left.stroke([0.04368, 0.05208, 0.00112], [-1.10593, -0.14585, 10.1479], 9)
    left.open_at(0)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.hold(37)
    right.hold(38)
    right.translate([-0.00441, 0.00633, 0.00064], [-17.20942, -2.59155, 6.55439], 37)
    right.translate([0.0012, -0.00409, 0.00335], [8.2599, -2.58836, -9.03645], 38)
    right.translate([0.0022, -0.01019, 0.00437], [2.62149, 2.28699, -0.10829], 37)
    right.hold(37)
    right.translate([-0.00664, 0.0153, -0.00139], [-11.74869, -5.52511, 6.20857], 38)
    right.translate([0.00269, -0.0066, 0.00042], [13.84661, 2.15162, -10.31089], 37)
    right.open_at(87)
    right.close_at(162)
    right.open_at(237)

    run_together({'left': left, 'right': right}, 300, step=advance_frame)

def variant_2(start):
    """Pool B using 8 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.lower(0.10728, [-0.03504, 0.08291], [21.12514, -6.62872, 16.00957], 37)
    left.lift(0.08845, [0.07208, -0.02298], [0.17237, -0.89546, 5.16532], 38)
    left.stroke([0.10628, -0.27622, -0.06619], [14.79394, 8.55909, -17.82951], 18)
    left.stroke([-0.08584, 0.17045, 0.07056], [-17.60231, -10.28172, 2.28673], 19)
    left.translate([-0.10337, 0.14877, -0.08954], [2.65381, -11.17452, -1.22915], 38)
    left.translate([0.09262, -0.02835, 0.06763], [41.82446, 19.73256, 29.03442], 37)
    left.stroke([-0.04433, 0.07378, 0.0651], [-30.39494, -47.34758, 12.03417], 28)
    left.stroke([0.04607, -0.13058, -0.06688], [22.94664, 6.2679, -14.97469], 9)
    left.turn([25.13091, 38.39622, -5.14494], [-0.00288, -0.03159, -0.03502], 38)
    left.translate([-0.05361, -0.01753, -0.00752], [-2.75288, -4.94738, -19.67922], 37)
    left.close_at(0)
    left.open_at(187)
    left.close_at(208)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.stroke([0.01814, -0.03489, 0.05047], [10.20561, 8.6228, -2.79807], 18)
    right.stroke([0.03251, 0.01971, -0.039], [-40.92289, -15.6174, -17.42645], 19)
    right.hold(38)
    right.translate([-0.04192, -0.06195, 0.0302], [15.69269, -1.47234, -7.50837], 37)
    right.translate([0.02811, 0.06862, -0.03802], [-9.18345, -0.50195, 4.79695], 38)
    right.translate([-0.00282, -0.0803, -0.00114], [63.29051, 3.89983, 4.77337], 37)
    right.hold(37)
    right.hold(38)
    right.hold(37)
    right.open_at(0)

    run_together({'left': left, 'right': right}, 300, step=advance_frame)

def variant_3(start):
    """Pool C using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.03822, -0.12818, -0.01606], [-19.68537, -7.40145, -23.1755], 37)
    right.translate([-0.04993, 0.24149, 0.02302], [19.04336, 13.52855, 49.75918], 38)
    right.translate([0.23449, -0.11449, 0.00614], [-4.54529, 3.0733, -23.62578], 37)
    right.translate([-0.26151, 0.04639, -0.00833], [13.70371, -5.28894, 19.27478], 38)
    right.translate([0.1651, -0.0985, -0.00269], [-10.88849, 5.23354, -18.84061], 37)
    right.turn([-25.07658, -32.34308, -14.03106], [0.01537, -0.04036, 0.0395], 37)
    right.stroke([-0.18851, 0.04605, -0.03376], [28.5916, 31.60062, 34.36826], 19)
    right.stroke([0.07665, -0.04366, -0.00944], [-5.21424, 1.21163, -1.36783], 19)
    right.translate([0.07835, -0.03047, -0.00079], [-13.25869, -7.97533, -29.91912], 37)
    right.close_at(47)

    run_together({'right': right}, 300, step=advance_frame)

def variant_4(start):
    """Pool D using 8 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.stroke([-0.02331, 0.06013, -0.01732], [-9.52504, 12.8359, 10.32858], 18)
    right.stroke([0.01174, -0.14638, -0.00433], [-8.83073, -0.17667, -12.85626], 19)
    right.stroke([-0.00895, -0.06094, -0.00189], [-3.08619, -0.12757, -18.32894], 10)
    right.stroke([-0.16711, 0.27522, 0.0017], [39.5574, -8.41934, 41.88923], 28)
    right.translate([-0.00816, -0.21799, -0.01078], [-13.36958, 5.36483, -37.78671], 37)
    right.translate([0.01179, 0.21139, 0.01276], [-0.67348, -0.9888, 39.30359], 38)
    right.translate([0.0352, -0.24789, -0.01078], [-13.49454, 0.28466, -44.80285], 37)
    right.translate([0.04876, 0.25953, 0.01482], [-11.46788, -3.83667, 53.78635], 37)
    right.translate([0.05157, -0.24218, -0.00155], [-8.94565, -2.90831, -50.85213], 38)
    right.stroke([-0.06298, 0.25584, 0.0051], [12.00329, 1.0784, 50.5962], 18)
    right.stroke([0.08614, -0.06982, -0.00506], [-22.99301, -3.9225, -6.91957], 19)
    right.close_at(0)

    run_together({'right': right}, 300, step=advance_frame)
