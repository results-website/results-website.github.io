from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'tshirt'

left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
left.begin(0, [0.48698, 0.18668, 0.31179], [1, 0, 0, 0])
left.translate([0.04534, -0.10412, 0.06965], [-32.30009, 36.31548, -0.30709], 93)
left.stroke([-0.01912, 0.12486, 0.19457], [-2.74593, -25.77344, 33.64853], 35)
left.stroke([-0.0957, -0.0125, -0.19602], [65.16394, 18.48809, -38.66608], 58)
left.translate([0.04594, -0.18162, -0.04117], [-37.62323, 2.45087, 10.93212], 94)
left.stroke([-0.1748, 0.14414, 0.10294], [5.35248, -39.34174, -32.95464], 46)
left.stroke([0.18763, 0.00744, -0.09073], [-29.2769, 64.20741, 35.00739], 47)
left.close_at(1)
left.open_at(345)
left.close_at(363)

right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
right.begin(0, [0.47302, -0.18668, 0.32821], [1, 0, 0, 0])
right.lift(0.18414, [0.09044, 0.05811], [-37.0554, 4.01409, 7.74368], 93)
right.translate([-0.2841, -0.07658, -0.15702], [39.95603, 25.17348, 0.33665], 93)
right.stroke([0.18331, 0.11198, 0.0262], [-43.55031, -9.90478, 7.20678], 47)
right.stroke([-0.05813, -0.03749, -0.03819], [36.36044, -4.43739, -7.26703], 47)
right.stroke([-0.1797, -0.05436, 0.11777], [-35.61309, -33.12878, 29.74934], 46)
right.stroke([0.22508, 0.00345, -0.07398], [24.21827, 34.20603, -29.85289], 47)
right.close_at(4)
right.open_at(18)
right.close_at(32)
right.open_at(349)

run_together({'left': left, 'right': right}, 374, step=advance_frame)
