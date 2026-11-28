from motion_plan import ArmPlan, run_together

def perform():

    left = ArmPlan(goto_pose, open_gripper, close_gripper, relative_to=None)
    left.begin(0, [0.36801, -0.00847, 0.26133], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.close_at(frame=0)
    left.translate([0.05092, 0.07417, -0.018], turn_deg=[-4.38835, 14.86049, 38.61465], frames=12)
    left.open_at(frame=16)
    left.translate([0.07666, -0.0345, 0.01922], turn_deg=[-12.85545, -7.14276, -9.31531], frames=12)
    left.open_at(frame=33)
    left.lift(meters=0.06343, drift_xy=[-0.00464, -0.05791], turn_deg=[47.43796, -16.40188, -6.47283], frames=12)
    left.translate([-0.00413, -0.04106, 0.00874], turn_deg=[36.52621, -24.48976, -14.60201], frames=20)
    left.translate([0.01479, 0.03514, 0.00408], turn_deg=[-28.79463, 17.23177, 13.18135], frames=5)
    left.translate([-0.03742, 0.0594, -0.0617], turn_deg=[-62.79121, 31.94507, -5.85928], frames=6)
    left.translate([-0.01319, 0.01981, -0.01106], turn_deg=[-34.67907, 15.453, 9.57399], frames=7)

    run_together({'left': left}, frame_count=75, step=advance_frame)

perform()
