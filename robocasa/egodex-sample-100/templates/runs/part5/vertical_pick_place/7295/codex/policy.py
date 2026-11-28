from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'plush'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.47129, -0.14564, 0.31993], [1, 0, 0, 0])
right.translate([-4e-05, 0.00046, 0.00047], [-4.91606, -3.0675, 5.88659], 9)
right.lift(0.07459, [0.03227, 0.04177], [-32.62078, 4.13823, 15.61437], 9)
right.translate([-0.00058, 0.04523, 0.03575], [-18.49608, -2.49164, 3.32084], 9)
right.lift(0.08256, [0.01763, -0.0945], [4.52279, -4.45801, -9.73791], 9)
right.translate([0.04045, -0.00932, -0.0045], [-3.90788, -2.48467, -14.44897], 8)
right.translate([0.00205, -0.02423, -0.00626], [-4.45195, 2.34815, -5.1837], 9)
right.lower(0.09224, [-0.07317, 0.05011], [11.53683, -9.57262, 17.13195], 9)
right.lower(0.08935, [-0.01178, 0.02069], [30.89094, -0.05761, 8.3593], 9)
right.close_at(0)

run_together({'right': right}, 72, step=advance_frame)
