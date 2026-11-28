from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'legos'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.49749, 0.18862, 0.31668], [1, 0, 0, 0])
left.translate([0.05582, -0.04278, 0.03699], [10.02006, -2.37189, 12.17404], 33)
left.translate([0.11335, -0.00726, 0.00754], [-12.5845, 10.46924, 35.5525], 34)
left.turn([-21.60525, 21.81186, -5.87697], [-0.01724, 0.00302, 0.00468], 33)
left.translate([-0.00828, -0.00889, -0.00472], [-13.01308, 5.94389, 8.04335], 34)
left.turn([21.10608, -23.9336, 1.60266], [0.0155, 0.03156, -0.00031], 33)
left.turn([28.14973, -1.52128, 11.86017], [0.00334, 0.01637, 0.02809], 33)
left.turn([-2.92284, 14.30396, -20.0866], [-0.01777, -0.01077, 0.00353], 34)
left.translate([-0.1332, 0.055, -0.05333], [-8.10335, -9.54448, -21.44053], 33)
left.close_at(36)
left.open_at(61)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.46251, -0.18862, 0.32332], [1, 0, 0, 0])
right.translate([0.16746, -0.03298, 0.0611], [-33.03669, -4.15966, -36.06528], 33)
right.turn([12.29705, 18.19301, 30.34542], [-0.02647, 0.02998, -0.00457], 34)
right.translate([-0.00489, 0.02469, 0.00463], [0.34019, -2.84479, 1.98067], 33)
right.translate([0.00146, -0.00061, 0.00101], [14.46173, 7.0254, -4.87524], 34)
right.translate([-0.00288, 0.0031, 0.00278], [-15.21513, -15.59446, 1.48895], 33)
right.turn([-9.01883, -14.13852, -19.82606], [0.03889, 0.00313, -0.0406], 33)
right.translate([-0.04015, 0.00372, 0.03207], [-2.43585, 11.26194, 6.49652], 34)
right.translate([-0.14043, -0.05728, -0.03976], [25.90969, 5.28436, 4.41459], 33)
right.close_at(188)
right.open_at(255)

run_together({'left': left, 'right': right}, 268, step=advance_frame)
