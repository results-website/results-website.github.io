from motion_plan import ArmPlan, run_together

# Object metadata supplies names only. These commands are wrist-relative.
# Object binding: 'food'

right = ArmPlan(goto_pose, open_gripper, close_gripper)
right.begin(0, [0.55654, -0.02579, 0.34406], [1, 0, 0, 0])
right.translate([0.14558, 0.17917, 0.01935], [-38.4597, 18.9023, -14.19437], 48)
right.stroke([-0.00935, -0.29095, -0.09189], [38.2427, 4.29136, -40.47989], 35)
right.stroke([-0.06282, 0.10253, 0.07061], [-1.9213, -22.2406, 19.09974], 12)
right.stroke([0.09857, 0.18279, 0.03786], [-31.39769, 4.70298, 15.59031], 12)
right.stroke([0.00118, -0.04026, 0.01795], [18.67575, -1.33366, -2.34179], 36)
right.stroke([-0.07671, -0.22347, -0.05421], [32.15793, -13.01309, -38.0958], 12)
right.stroke([-0.04786, 0.07228, 0.00903], [-25.44026, -1.9562, 34.42326], 35)
right.stroke([0.04717, -0.10084, -0.03223], [1.22571, 46.79511, -24.09935], 24)
right.stroke([0.05552, 0.24896, 0.03279], [-26.79121, 17.99407, 36.29907], 24)
right.translate([-0.12558, -0.24412, -0.01269], [17.47932, -11.21793, -50.98768], 48)
right.translate([0.13469, 0.1855, 0.01953], [-29.57468, -33.31436, 30.41703], 47)
right.translate([-0.06455, -0.23165, -0.09814], [71.22052, -15.44484, -34.31942], 48)
right.open_at(53)
right.close_at(158)
right.open_at(229)
right.close_at(320)

run_together({'right': right}, 382, step=advance_frame)
