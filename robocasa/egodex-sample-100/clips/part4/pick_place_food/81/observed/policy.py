from motion_plan import ArmPlan, run_together

def perform():

    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0, relative_to=None)
    left.begin(0, [0.2874, 0.00047, 0.27233], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.open_at(frame=35)
    left.lower(meters=0.02933, drift_xy=[-0.00082, 0.00035], turn_deg=[13.4305, -7.704, -0.78255], frames=63)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1, relative_to=None)
    right.begin(0, [0.70748, -0.15757, 0.33419], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.close_at(frame=0)
    right.translate([-0.00082, 0.01192, 0.00491], turn_deg=[-4.45638, -0.98109, 0.68052], frames=8)
    right.translate([-0.01755, 0.15404, -0.01998], turn_deg=[-45.33309, 6.55488, 32.28551], frames=8)
    right.lower(meters=0.03335, drift_xy=[-0.00872, 0.02847], turn_deg=[-11.20334, 8.94854, 4.93592], frames=7)
    right.lift(meters=0.02043, drift_xy=[0.00354, 0.00593], turn_deg=[1.24002, -6.55123, -2.05696], frames=3)
    right.lift(meters=0.12684, drift_xy=[-0.01233, 0.06597], turn_deg=[27.28896, -17.57808, 1.90463], frames=6)
    right.translate([0.01897, 0.02843, -0.00468], turn_deg=[-3.25362, 5.76675, -2.69821], frames=4)
    right.lower(meters=0.01872, drift_xy=[0.01358, -0.00782], turn_deg=[-8.75606, 4.07839, -4.78692], frames=4)
    right.translate([-0.00019, -0.0754, 0.03316], turn_deg=[16.60441, -10.85833, -7.06431], frames=5)
    right.translate([0.01357, -0.10453, -0.01333], turn_deg=[11.25974, 0.99081, -14.31343], frames=4)
    right.translate([-0.00327, -0.1411, -0.08646], turn_deg=[20.95527, 3.18049, -16.45868], frames=6)
    right.translate([-0.00718, -0.02499, 0.0013], turn_deg=[21.36974, -11.08662, 0.23333], frames=3)
    right.turn(rotvec_deg=[-10.65155, 4.95215, 1.87593], drift_m=[0.0032, 0.01476, 0.00127], frames=5)

    run_together({'left': left, 'right': right}, frame_count=64, step=advance_frame)

perform()
