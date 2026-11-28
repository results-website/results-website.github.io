from motion_plan import ArmPlan, run_together

def perform():

    right = ArmPlan(goto_pose, open_gripper, close_gripper, relative_to=None)
    # A pinch followed by a lift suggests a candidate grasp location.
    right_site, _ = sample_grasp_pose('right pinch site')
    right.begin(0, right_site + [-0.0809, -0.13993, -0.04523], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=0)
    right.hold(frames=11)
    right.translate([0.05015, 0.12352, -0.00756], turn_deg=[-53.33397, -15.44301, 15.97131], frames=11)
    right.translate([0.01682, 0.02209, -0.02544], turn_deg=[-16.27556, 8.99786, -4.58469], frames=7)
    right.close_at(frame=31)
    right.open_at(frame=37)
    right.close_at(frame=42)
    right.lift(meters=0.08498, drift_xy=[0.01074, -0.01424], turn_deg=[24.3329, -9.95704, 4.4796], frames=15)
    right.translate([0.02388, -0.03008, 0.03778], turn_deg=[2.40533, -15.92612, -14.1108], frames=31)
    right.lower(meters=0.04057, drift_xy=[-0.00437, -0.03311], turn_deg=[-7.56925, 20.37853, -2.31401], frames=85)
    right.translate([0.0064, -0.00981, 0.00401], turn_deg=[1.38325, -2.19088, -3.21861], frames=280)
    right.translate([-0.01516, 0.05468, -0.02454], turn_deg=[26.20402, 21.31688, 10.94404], frames=12)
    right.lower(meters=0.06632, drift_xy=[0.01317, 0.00633], turn_deg=[-2.50542, 11.36538, -2.40302], frames=18)
    right.translate([-0.12236, -0.0798, 0.03491], turn_deg=[28.24559, -17.45379, -8.95135], frames=19)

    run_together({'right': right}, frame_count=490, step=advance_frame)

perform()
