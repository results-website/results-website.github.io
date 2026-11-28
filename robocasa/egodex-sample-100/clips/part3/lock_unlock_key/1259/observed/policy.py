from motion_plan import ArmPlan, run_together

def perform():

    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0, relative_to=None)
    left.begin(0, [0.55706, 0.05657, 0.27354], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.close_at(frame=0)
    left.open_at(frame=29)
    left.translate([-0.06435, -0.03558, 0.00733], turn_deg=[11.3287, -21.84999, -24.90157], frames=37)
    left.translate([-0.02191, -0.00612, 0.00888], turn_deg=[-6.39223, 13.05487, -10.17543], frames=9)
    left.turn(rotvec_deg=[7.83766, -0.99986, 12.78696], drift_m=[0.00588, -0.00359, -0.01193], frames=41)
    left.translate([-0.01519, -0.00338, -0.01408], turn_deg=[1.47706, 18.3757, -7.39133], frames=9)
    left.translate([0.02466, 0.01379, -0.023], turn_deg=[22.95792, -35.89065, 4.07643], frames=6)
    left.translate([0.02183, 0.01273, 0.00738], turn_deg=[-2.41515, -3.79585, 6.11906], frames=6)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1, relative_to=None)
    # A pinch followed by a lift suggests a candidate grasp location.
    right_site, _ = sample_grasp_pose('right pinch site')
    right.begin(0, right_site + [0.08006, -0.10503, 0.01639], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.translate([-0.05455, 0.07457, 0.02675], turn_deg=[-0.80235, -9.21155, 12.1395], frames=10)
    right.open_at(frame=11)
    right.lower(meters=0.05153, drift_xy=[-0.01469, 0.02351], turn_deg=[-8.89588, 11.02873, 0.36764], frames=7)
    right.translate([-0.01093, 0.00788, 0.0047], turn_deg=[5.34675, 5.28146, 4.04803], frames=10)
    right.close_at(frame=29)
    right.lift(meters=0.05146, drift_xy=[0.00153, -0.01257], turn_deg=[24.98727, 14.61322, 3.03978], frames=10)
    right.lower(meters=0.01963, drift_xy=[-0.00111, 0.00859], turn_deg=[-13.03208, -14.13076, -2.78775], frames=39)
    right.turn(rotvec_deg=[11.96652, 17.85494, 6.19283], drift_m=[-0.01232, 0.00517, 0.00957], frames=12)
    right.translate([0.08091, -0.06651, -0.0061], turn_deg=[-11.2797, -17.88686, -28.11708], frames=20)

    run_together({'left': left, 'right': right}, frame_count=109, step=advance_frame)

perform()
