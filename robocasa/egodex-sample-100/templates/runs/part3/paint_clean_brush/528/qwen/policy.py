from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'paint brush'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.50206, -0.24126, 0.34374], [1, 0, 0, 0])
right.turn([23.97175, 8.02682, -6.60413], [-0.03366, -0.04894, -0.03916], 75)
right.stroke([-0.01552, -0.02774, -0.02154], [3.92185, 5.9251, -0.52422], 66)
right.stroke([-0.008, 0.02768, 0.02979], [-21.4862, -14.36807, 6.03265], 9)
right.lower(0.02883, [0.0145, -0.01746], [-3.71428, 11.5591, -2.84513], 74)
right.hold(75)
right.close_at(1)

run_together({'right': right}, 300, step=advance_frame)
