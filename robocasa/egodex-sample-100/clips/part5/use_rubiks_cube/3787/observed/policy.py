from motion_plan import ArmPlan, run_together

def perform():

    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0, relative_to=None)
    left.begin(0, [0.52737, 0.03216, 0.25777], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.open_at(frame=2)
    left.translate([-0.04692, -0.02581, -0.02942], turn_deg=[23.43548, 0.42413, -28.3678], frames=9)
    left.lift(meters=0.05103, drift_xy=[0.00165, 0.00086], turn_deg=[-35.74161, 8.06624, 2.60752], frames=26)
    left.translate([0.00514, 0.00517, 0.00656], turn_deg=[-4.98911, -0.01278, 2.35823], frames=51)
    left.close_at(frame=107)
    left.turn(rotvec_deg=[14.60722, -26.35297, 22.73707], drift_m=[0.01061, 0.01005, 0.00777], frames=24)
    left.open_at(frame=115)
    left.translate([-0.03219, -0.03058, -0.03107], turn_deg=[12.87516, 13.22423, -23.31366], frames=9)
    left.translate([0.02109, 0.01295, -0.01977], turn_deg=[10.51405, -4.60141, 11.64924], frames=38)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1, relative_to=None)
    right.begin(0, [0.49485, -0.07312, 0.29354], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.translate([-0.01995, 0.05312, -0.03234], turn_deg=[6.04368, 20.88615, 38.88041], frames=10)
    right.open_at(frame=56)
    right.lift(meters=0.0338, drift_xy=[-0.0073, 0.00178], turn_deg=[16.46318, -5.68572, 2.9176], frames=79)
    right.lower(meters=0.03065, drift_xy=[0.02289, -0.01061], turn_deg=[-20.77595, 2.28626, -16.43817], frames=19)
    right.translate([-0.01739, 0.01746, 0.01332], turn_deg=[16.61839, 4.40277, 15.72748], frames=20)
    right.lower(meters=0.03582, drift_xy=[0.00273, 0.00822], turn_deg=[-31.46884, -7.6999, -3.69414], frames=12)
    right.translate([-0.00529, 0.00447, -0.00049], turn_deg=[5.83103, 6.50445, 4.05342], frames=17)

    run_together({'left': left, 'right': right}, frame_count=158, step=advance_frame)

perform()
