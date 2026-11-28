from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'toys'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.41199, 0.24184, 0.37535], [1, 0, 0, 0])
left.hold(13)
left.translate([-0.00043, 0.00427, -0.01101], [-2.2199, -5.2731, 3.43334], 14)
left.hold(13)
left.hold(14)
left.translate([0.0166, 0.01814, 0.00124], [-14.2242, 5.84396, -2.6102], 13)
left.translate([-0.02176, -0.00424, -0.00166], [-0.46166, 1.60864, -1.37866], 13)
left.translate([0.01581, 0.01964, 0.00044], [-13.59915, 3.13179, -6.53015], 14)
left.turn([-7.65353, -25.59933, 34.55853], [-0.0023, 0.00158, -0.00023], 13)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.54801, -0.24184, 0.26465], [1, 0, 0, 0])
right.translate([0.14341, 0.00228, 0.06537], [-11.219, 10.63452, -8.86958], 13)
right.translate([0.25335, -0.01956, -0.02889], [-29.82291, 46.58553, -14.65737], 14)
right.lift(0.07397, [-0.0807, -0.0293], [23.88861, -35.95445, -8.63481], 13)
right.translate([-0.22754, -0.09938, -0.01349], [3.75959, -50.38389, -9.74884], 14)
right.translate([-0.13158, -0.02014, -0.05751], [-2.88473, 53.4651, -7.52455], 13)
right.translate([0.09261, 0.11932, -0.08003], [-4.64436, -3.20072, 9.51317], 13)
right.translate([0.08354, 0.16104, 0.00145], [-7.55188, 8.45612, -10.6524], 14)
right.stroke([0.07412, 0.01614, -0.01061], [0.43644, 0.04571, -0.90613], 6)
right.stroke([-0.04247, 0.01327, -0.00842], [-0.19164, -4.84556, 1.3757], 7)
right.open_at(16)
right.close_at(45)
right.open_at(59)

run_together({'left': left, 'right': right}, 108, step=advance_frame)
