from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'roller'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.442, -0.28441, 0.33349], [1, 0, 0, 0])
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
