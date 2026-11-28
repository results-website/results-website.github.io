from motion_plan import ArmPlan, run_together

def perform():

    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0, relative_to=None)
    left.begin(0, [0.49262, 0.09127, 0.26682], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.open_at(frame=0)
    left.translate([-0.04863, -0.08039, 0.05774], turn_deg=[-14.27061, -7.55834, -10.96829], frames=12)
    left.lift(meters=0.05231, drift_xy=[0.01399, 0.02932], turn_deg=[-19.50219, -4.28963, 7.51745], frames=13)
    left.translate([0.02305, 0.02286, -0.00368], turn_deg=[0.60908, 3.3491, 9.27441], frames=4)
    left.translate([0.06568, 0.06903, -0.08687], turn_deg=[22.68512, 13.32138, 23.84326], frames=9)
    left.lower(meters=0.04756, drift_xy=[0.00596, 0.02783], turn_deg=[21.7372, 6.69923, 4.93783], frames=11)
    left.translate([-0.00914, -0.03809, 0.00663], turn_deg=[10.92494, -8.40244, -7.50805], frames=4)
    left.translate([-0.05521, -0.12053, 0.00397], turn_deg=[1.76861, -7.32271, -22.99155], frames=6)
    left.translate([-0.01967, -0.02831, -0.0286], turn_deg=[12.05238, 1.73136, -3.88027], frames=5)
    left.lift(meters=0.02663, drift_xy=[0.01571, 0.01159], turn_deg=[-31.14023, 21.11201, 10.86154], frames=14)
    left.translate([0.02215, 0.07522, 0.03543], turn_deg=[-2.01796, 1.1069, 1.2932], frames=10)
    left.translate([-0.03093, 0.04476, -0.00959], turn_deg=[-5.99806, 19.31621, -14.52652], frames=17)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1, relative_to=None)
    right.begin(0, [0.473, -0.05093, 0.3462], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=5)
    right.translate([-0.00279, 0.00786, -0.00428], turn_deg=[-0.34896, 1.57063, 1.30671], frames=20)
    right.translate([-0.02962, 0.06366, -0.0479], turn_deg=[-10.40712, 19.3929, 11.62929], frames=13)
    right.translate([0.07585, -0.12727, 0.05453], turn_deg=[19.10468, -4.27459, -25.5282], frames=12)
    right.translate([0.04142, -0.11536, -0.07384], turn_deg=[16.70831, 34.711, -15.80559], frames=13)
    right.translate([-0.00745, -0.02434, 0.01814], turn_deg=[-33.11889, -2.40411, -12.89157], frames=6)
    right.translate([0.00068, 0.05843, -0.01547], turn_deg=[40.34102, 8.60829, 21.9457], frames=7)
    right.translate([0.01082, -0.06744, 0.00931], turn_deg=[-34.61494, -11.51671, -25.3509], frames=11)
    right.translate([-0.03634, 0.09714, 0.04451], turn_deg=[1.22289, -8.41234, 29.65241], frames=5)
    right.open_at(frame=89)
    right.translate([-0.09624, 0.12321, -0.02455], turn_deg=[-8.63092, 12.74525, 42.48476], frames=4)
    right.translate([-0.07094, 0.06529, -0.04759], turn_deg=[-11.9729, 5.74493, 18.34402], frames=4)
    right.translate([-0.02066, 0.02078, -0.01648], turn_deg=[-0.2636, 2.21266, 4.08274], frames=4)
    right.translate([0.0295, -0.01222, 0.01262], turn_deg=[3.54242, -12.7811, -8.69595], frames=6)

    run_together({'left': left, 'right': right}, frame_count=106, step=advance_frame)

perform()
