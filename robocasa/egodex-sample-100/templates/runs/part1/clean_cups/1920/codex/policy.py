from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'cups'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.45099, 0.13326, 0.35056], [1, 0, 0, 0])
left.translate([0.09057, 0.14018, 0.02833], [27.21722, 11.70629, 54.13122], 37)
left.stroke([-0.07435, 0.0266, -0.00524], [-17.68859, 6.44754, -5.62782], 10)
left.stroke([0.04177, -0.03161, -0.00029], [-45.09448, 34.45277, 3.07892], 28)
left.stroke([0.03388, -0.02623, -0.00538], [-3.21967, 0.04127, 8.09802], 9)
left.stroke([-0.02958, 0.0181, -0.01894], [0.91971, -16.66459, -15.48971], 28)
left.translate([-1e-05, -0.00297, 0.00034], [7.33519, -7.37929, -7.9752], 38)
left.hold(37)
left.turn([22.029, -30.31779, -1.01652], [-0.0028, 0.0033, 0.01165], 37)
left.translate([0.00365, 0.01319, 0.00941], [-2.58148, 6.69314, -4.4248], 38)
left.turn([-42.62793, 73.71119, -38.46117], [-0.00242, 0.00382, -0.00017], 37)
left.close_at(0)
left.open_at(41)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.50901, -0.13326, 0.28944], [1, 0, 0, 0])
right.translate([0.00254, -0.00689, -0.00566], [-11.37715, -0.46142, -0.80118], 37)
right.turn([29.95437, 8.33102, -32.32132], [0.0187, -0.04397, -0.00693], 38)
right.lift(0.14824, [0.0974, 0.12914], [-83.05892, -29.69662, 15.58056], 37)
right.translate([-0.03571, -0.05344, -0.05216], [39.13605, 27.72135, 1.52899], 38)
right.stroke([0.00618, -0.07302, -0.10077], [21.11576, 13.04181, -17.49702], 9)
right.stroke([-0.07037, 0.03814, 0.05555], [-36.06897, -5.45965, 41.59787], 28)
right.translate([0.07268, 0.13966, 0.03838], [10.48373, 27.63304, 2.24781], 37)
right.translate([0.00894, -0.0124, 0.00517], [-1.64096, -6.60814, 2.35674], 38)
right.translate([0.00408, -0.01488, 0.01346], [8.64623, -8.75855, 3.09322], 37)
right.open_at(0)
right.close_at(37)
right.open_at(64)
right.close_at(139)
right.open_at(168)

run_together({'left': left, 'right': right}, 300, step=advance_frame)
