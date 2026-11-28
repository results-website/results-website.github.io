from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'utensils'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.46965, 0.2135, 0.32596], [1, 0, 0, 0])
left.turn([15.84497, 0.07681, 57.98141], [0.03031, 0.05054, 0.02508], 63)
left.translate([0.02547, -0.091, -0.02411], [-38.24982, 12.83199, -36.10931], 63)
left.turn([-10.59024, -25.1392, -6.56269], [-0.0081, 0.00669, -0.00956], 63)
left.translate([-0.00466, 0.01049, 0.00045], [11.7883, 14.88906, 1.72261], 63)
left.turn([-87.60266, 33.162, 50.41681], [0.0204, 0.00868, 0.01423], 62)
left.turn([53.92713, -18.8835, -50.39801], [-0.03712, -0.0156, -0.01545], 63)
left.turn([-22.46119, 42.31886, -30.67055], [0.01429, 0.02342, 0.01164], 63)
left.stroke([0.03527, 0.0724, 0.02436], [17.98121, -7.8515, 104.3722], 32)
left.stroke([-0.04651, -0.06793, -0.02592], [14.83011, -1.07356, -52.03406], 31)
left.close_at(19)
left.open_at(49)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.49035, -0.2135, 0.31404], [1, 0, 0, 0])
right.translate([0.02529, 0.09051, 0.01296], [-27.74435, 93.45151, 45.60363], 63)
right.translate([-0.01071, 0.09451, 0.00241], [72.50976, -6.85999, 10.59273], 63)
right.turn([41.84836, -9.92143, 3.94402], [0.00573, 0.00434, -0.03587], 63)
right.stroke([0.00947, -0.04455, 0.00859], [13.4005, 11.56927, -35.37605], 32)
right.stroke([-0.01812, 0.0607, -0.004], [-40.47734, -29.83454, 6.18933], 31)
right.turn([-12.7861, 19.86275, 4.29464], [0.01365, -0.03972, -0.0046], 62)
right.turn([10.63008, -18.28739, -14.30683], [-0.02241, 0.03088, 0.0277], 63)
right.turn([-17.34047, 5.80426, 17.48365], [0.01464, -0.03066, -0.01247], 63)
right.turn([22.96022, 17.81644, -23.60063], [-0.00819, 0.00836, -0.01014], 63)
right.close_at(0)
right.open_at(8)
right.close_at(294)
right.open_at(375)
right.close_at(411)
right.open_at(435)

run_together({'left': left, 'right': right}, 504, step=advance_frame)
