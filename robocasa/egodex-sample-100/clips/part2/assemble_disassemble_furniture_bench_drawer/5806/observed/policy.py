from motion_plan import ArmPlan, run_together

def perform():

    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0, relative_to=None)
    left.begin(0, [0.55017, 0.26062, 0.24414], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.open_at(frame=0)
    left.translate([0.00154, -0.01471, 6e-05], turn_deg=[0.83064, 1.4227, -2.58468], frames=28)
    left.translate([-0.02094, -0.13305, 0.05864], turn_deg=[6.89153, -2.75462, -27.76326], frames=7)
    left.translate([-0.03803, -0.09717, 0.01806], turn_deg=[34.16346, -18.50281, -15.01671], frames=6)
    left.lower(meters=0.021, drift_xy=[0.01238, -0.01599], turn_deg=[-20.05612, 24.29947, -4.78784], frames=35)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1, relative_to=None)
    right.begin(0, [0.3836, -0.05442, 0.27315], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.translate([0.00151, 0.03434, 0.01268], turn_deg=[-2.15343, 1.19683, 2.46764], frames=7)
    right.translate([0.01758, 0.07917, -0.01191], turn_deg=[-8.67198, 8.4026, 2.08477], frames=7)
    right.close_at(frame=20)
    right.lower(meters=0.04612, drift_xy=[0.00855, 0.0262], turn_deg=[-12.06278, 7.75064, 2.67815], frames=7)
    right.translate([-0.02451, -0.04118, 0.01857], turn_deg=[2.38499, -1.51793, 1.41162], frames=7)
    right.translate([0.03151, -0.07622, 0.01981], turn_deg=[4.55664, -5.22616, -13.99449], frames=9)
    right.translate([0.01935, -0.00327, 0.00249], turn_deg=[4.62684, 2.70004, -1.12429], frames=31)
    right.translate([0.02975, 0.00492, -0.0212], turn_deg=[0.17552, 9.11589, -7.37592], frames=8)

    run_together({'left': left, 'right': right}, frame_count=77, step=advance_frame)

perform()
