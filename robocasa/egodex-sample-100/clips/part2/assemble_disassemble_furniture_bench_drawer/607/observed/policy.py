from motion_plan import ArmPlan, run_together

def perform():

    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0, relative_to=None)
    left.begin(0, [0.48118, 0.05721, 0.32071], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.open_at(frame=0)
    left.lift(meters=0.05725, drift_xy=[0.01085, 0.00627], turn_deg=[-11.57635, 4.61949, -0.30659], frames=13)
    left.translate([-0.01361, -0.04568, -0.03915], turn_deg=[18.35728, -5.6483, -14.99265], frames=25)
    left.translate([0.03924, 0.08869, -0.00957], turn_deg=[-29.78252, 8.53306, 20.58427], frames=12)
    left.hold(frames=21)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1, relative_to=None)
    # A pinch followed by a lift suggests a candidate grasp location.
    right_site, _ = sample_grasp_pose('right pinch site')
    right.begin(0, right_site + [-0.14872, -0.10097, -0.01365], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=2)
    right.turn(rotvec_deg=[-16.3765, -6.28769, 0.73985], drift_m=[0.00012, 0.01567, 0.00496], frames=8)
    right.translate([0.10304, 0.09118, 0.01829], turn_deg=[-9.12953, -0.76601, -18.08881], frames=11)
    right.close_at(frame=26)
    right.translate([0.04707, -0.00663, -0.01285], turn_deg=[-8.46465, -5.96491, -7.10139], frames=10)
    right.translate([-0.10928, -0.0502, 0.02321], turn_deg=[-2.98882, -13.33591, 24.03138], frames=12)
    right.translate([0.08831, -0.08954, 0.01954], turn_deg=[0.75442, -0.90741, -26.88584], frames=7)
    right.translate([0.07715, -0.0291, -0.07321], turn_deg=[-2.93588, 10.79703, -14.0749], frames=8)
    right.translate([-0.00894, -0.02293, 0.00721], turn_deg=[3.35677, 3.66381, -3.55455], frames=6)
    right.open_at(frame=65)
    right.translate([-0.09065, -0.04531, 0.0369], turn_deg=[2.89673, 2.84919, 3.99893], frames=9)

    run_together({'left': left, 'right': right}, frame_count=72, step=advance_frame)

perform()
