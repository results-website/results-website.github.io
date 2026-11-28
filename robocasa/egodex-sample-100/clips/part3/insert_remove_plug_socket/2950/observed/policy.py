from motion_plan import ArmPlan, run_together

def perform():

    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0, relative_to=None)
    left.begin(0, [0.48333, 0.09057, 0.29705], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.open_at(frame=0)
    left.lower(meters=0.03081, drift_xy=[0.0144, 0.00766], turn_deg=[27.77574, -3.12576, 9.15678], frames=6)
    left.translate([0.02045, -0.01355, 0.01708], turn_deg=[11.12345, 2.19083, -2.79685], frames=7)
    left.lower(meters=0.03404, drift_xy=[0.00744, -0.0238], turn_deg=[9.87499, 1.52125, -5.60407], frames=8)
    left.lift(meters=0.03455, drift_xy=[0.00292, 0.01076], turn_deg=[-13.34092, 2.92205, 2.84001], frames=3)
    left.lift(meters=0.12818, drift_xy=[-0.03446, 0.02643], turn_deg=[-62.17276, 1.77097, -2.14878], frames=5)
    left.translate([-0.06788, -0.07316, -0.01445], turn_deg=[5.31168, 5.86581, -19.30353], frames=4)
    left.lower(meters=0.10685, drift_xy=[-0.0353, -0.04502], turn_deg=[16.50047, 22.62328, -7.01571], frames=5)
    left.translate([0.03525, 0.02941, -0.01903], turn_deg=[-3.558, 7.66944, 14.63892], frames=4)
    left.translate([0.09132, 0.00944, 0.03062], turn_deg=[-7.44441, -9.07996, 9.99533], frames=7)
    left.lift(meters=0.02407, drift_xy=[0.00307, 0.00582], turn_deg=[0.73342, -19.82318, 7.92337], frames=11)
    left.lift(meters=0.03862, drift_xy=[-0.01488, 0.00627], turn_deg=[3.03437, -8.24536, 1.55196], frames=3)
    left.lift(meters=0.16581, drift_xy=[-0.08837, 0.03833], turn_deg=[-23.05388, -17.06722, -12.59412], frames=5)
    left.lower(meters=0.0428, drift_xy=[-0.01639, -0.01517], turn_deg=[2.54495, 8.84137, -9.08251], frames=4)
    left.lower(meters=0.15044, drift_xy=[0.01903, -0.04163], turn_deg=[-0.94893, 30.59029, -12.74264], frames=8)
    left.lower(meters=0.05544, drift_xy=[-0.00323, -0.01478], turn_deg=[9.90606, 14.82216, -3.89934], frames=12)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1, relative_to=None)
    right.begin(0, [0.43897, -0.17957, 0.3208], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=0)
    right.lower(meters=0.03457, drift_xy=[0.01345, -0.00693], turn_deg=[-5.61569, 12.51004, -6.50888], frames=24)
    right.close_at(frame=26)
    right.translate([0.00987, 0.07843, 0.02354], turn_deg=[-22.25398, -0.05144, 12.90532], frames=6)
    right.translate([0.03646, 0.11283, -0.06737], turn_deg=[-25.90087, 9.70599, 12.61504], frames=10)
    right.hold(frames=30)
    right.open_at(frame=71)
    right.translate([-0.02524, -0.11479, 0.06374], turn_deg=[19.18859, -2.7821, -16.85096], frames=9)
    right.translate([-0.02651, -0.05324, -0.02665], turn_deg=[6.04359, -7.9511, -8.88999], frames=13)

    run_together({'left': left, 'right': right}, frame_count=93, step=advance_frame)

perform()
