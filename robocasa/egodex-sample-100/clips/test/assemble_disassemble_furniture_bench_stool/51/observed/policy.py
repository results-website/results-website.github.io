from motion_plan import ArmPlan, run_together

def perform():

    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0, relative_to=None)
    left.begin(0, [0.39723, 0.1082, 0.29068], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.open_at(frame=9)
    left.translate([0.02089, -0.01047, 0.01524], turn_deg=[1.4318, 2.87396, 1.53962], frames=16)
    left.translate([0.06865, -0.05392, -0.02193], turn_deg=[20.47676, -7.10905, 2.78247], frames=8)
    left.translate([0.01591, -0.03706, -0.04039], turn_deg=[11.55224, -7.09553, -4.58113], frames=7)
    left.translate([-0.00399, -0.00102, -0.00382], turn_deg=[5.26799, -5.60891, -0.77607], frames=53)
    left.translate([-0.00822, 0.01055, 0.00852], turn_deg=[-2.11898, 5.74012, -0.9694], frames=5)
    left.translate([-0.07214, 0.07956, 0.08184], turn_deg=[-39.19034, 20.70401, 3.87728], frames=12)
    left.lower(meters=0.03834, drift_xy=[-0.01563, 0.02894], turn_deg=[-1.25184, 3.47645, 1.68438], frames=8)
    left.translate([0.01044, 0.00635, 0.00513], turn_deg=[-5.44837, -0.83294, 4.0497], frames=20)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1, relative_to=None)
    right.begin(0, [0.36613, -0.09339, 0.27663], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.translate([0.00539, -0.00871, 0.00631], turn_deg=[4.15676, 1.80546, -2.50728], frames=12)
    right.open_at(frame=19)
    right.translate([0.08361, -0.082, 0.07284], turn_deg=[4.11648, -8.3222, -24.23057], frames=12)
    right.lower(meters=0.07138, drift_xy=[0.03706, 0.00561], turn_deg=[-10.40045, 10.47809, -0.44999], frames=9)
    right.hold(frames=13)
    right.lift(meters=0.04842, drift_xy=[0.00102, 0.00797], turn_deg=[6.38048, -2.99841, 1.86266], frames=5)
    right.lift(meters=0.09154, drift_xy=[-0.00383, 0.03583], turn_deg=[1.60864, -13.95284, 2.29753], frames=5)
    right.translate([-0.00648, 0.06295, 0.03568], turn_deg=[-0.26525, -6.14818, 9.31703], frames=5)
    right.translate([0.01365, 0.05848, -0.0546], turn_deg=[-10.60478, 8.14055, 4.92306], frames=7)
    right.lower(meters=0.07574, drift_xy=[0.00253, 0.00594], turn_deg=[-6.82667, 6.58665, 1.18285], frames=9)
    right.translate([-0.00773, -0.00477, 0.00805], turn_deg=[-0.65496, -1.46466, 0.28129], frames=9)
    right.translate([-0.04763, -0.04902, 0.06391], turn_deg=[15.01012, -6.26333, 0.3293], frames=8)
    right.translate([-0.03839, -0.03027, -0.00409], turn_deg=[5.99639, 2.63123, 1.22854], frames=5)
    right.lower(meters=0.11249, drift_xy=[-0.03384, -0.00318], turn_deg=[-3.43911, 15.94511, 4.26141], frames=12)
    right.translate([-0.00269, 0.00389, -0.00391], turn_deg=[-5.07493, -4.37129, 1.65321], frames=18)

    run_together({'left': left, 'right': right}, frame_count=130, step=advance_frame)

perform()
