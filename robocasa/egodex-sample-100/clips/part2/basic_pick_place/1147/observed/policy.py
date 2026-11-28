from motion_plan import ArmPlan, run_together

def perform():

    right = ArmPlan(goto_pose, open_gripper, close_gripper, relative_to=None)
    # A pinch followed by a lift suggests a candidate grasp location.
    right_site, _ = sample_grasp_pose('right pinch site')
    right.begin(0, right_site + [0.01783, 0.00881, 0.05237], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=2)
    right.lower(meters=0.05682, drift_xy=[-0.02419, -0.00912], turn_deg=[-6.66078, 25.64375, -4.50253], frames=10)
    right.close_at(frame=12)
    right.lift(meters=0.09882, drift_xy=[0.02312, 0.03478], turn_deg=[-6.09524, -10.62233, 7.93269], frames=13)
    right.translate([0.1159, 0.04308, -0.01056], turn_deg=[-0.37013, 2.9093, -0.09328], frames=10)
    right.lower(meters=0.04984, drift_xy=[0.0467, 0.00344], turn_deg=[-5.59435, 0.50929, -5.36022], frames=9)

    run_together({'right': right}, frame_count=43, step=advance_frame)

perform()
