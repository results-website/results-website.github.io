from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'dominoes'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.43496, -0.21054, 0.3171], [1, 0, 0, 0])
right.stroke([0.00695, -0.07743, 0.00683], [-38.83466, -9.73577, -24.59167], 98)
right.stroke([0.01112, 0.1553, -0.00715], [51.66356, 11.65281, 24.78267], 296)
right.translate([0.0214, -0.10057, 0.04497], [-80.89767, -4.58583, -12.30357], 393)
right.translate([-0.00544, 0.09278, -0.04132], [34.81874, -7.57626, 14.60123], 393)
right.translate([0.01236, -0.05963, 0.0267], [2.2202, -1.37058, -15.26687], 394)
right.stroke([0.00749, -0.04483, 0.02995], [-34.41974, 25.49211, -1.22676], 197)
right.stroke([0.01317, 0.07707, -0.03104], [22.66855, -14.28808, 4.90395], 197)
right.stroke([-0.0137, -0.13245, 0.03143], [-16.17465, 22.25807, -24.5453], 98)
right.stroke([0.01994, 0.10983, -0.05283], [21.25852, -28.65601, 19.46864], 295)
right.stroke([-0.00793, -0.06953, 0.0675], [-24.33268, 29.48593, 2.73107], 196)
right.stroke([0.03193, 0.05616, -0.06417], [17.26186, -31.43383, -11.31239], 197)
right.stroke([-0.12552, -0.12042, 0.01827], [-16.11005, 8.96843, 21.19474], 197)
right.stroke([0.0406, 0.07889, -0.02923], [46.63655, -13.8003, -9.12009], 197)
right.close_at(0)
right.open_at(25)
right.close_at(116)
right.open_at(639)
right.close_at(645)
right.open_at(894)
right.close_at(903)

run_together({'right': right}, 3149, step=advance_frame)
