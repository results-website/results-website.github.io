from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'big plastic bag'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.51862, 0.14935, 0.30407], [1, 0, 0, 0])
left.translate([0.0796, -0.02717, 0.03582], [3.00111, 3.57811, 23.97041], 34)
left.translate([-0.06487, 0.02086, 0.04846], [-12.18611, 4.38174, -14.26154], 35)
left.turn([3.04836, -36.90645, 5.17866], [-0.00171, -0.03994, -0.01106], 35)
left.translate([0.03747, 0.07478, -0.02268], [-4.97653, 34.85952, 4.64081], 34)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.44138, -0.14935, 0.33593], [1, 0, 0, 0])
right.stroke([0.07257, 0.04164, -0.005], [-26.50055, 4.39122, -15.2055], 17)
right.stroke([-0.03002, 0.00052, 0.03392], [6.5886, -12.83624, 3.40909], 17)
right.turn([0.47755, 26.17066, -12.61313], [0.02398, 0.00883, -0.00649], 35)
right.lift(0.04178, [-0.04528, -0.00548], [7.72046, -3.12954, 21.36334], 35)
right.turn([-10.81683, -26.17796, 4.22506], [0.01313, 0.00066, -0.03293], 34)
right.open_at(2)

run_together({'left': left, 'right': right}, 139, step=advance_frame)
