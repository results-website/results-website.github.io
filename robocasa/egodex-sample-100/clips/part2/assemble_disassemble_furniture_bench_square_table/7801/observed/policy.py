from motion_plan import ArmPlan, run_together

def perform():

    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0, relative_to=None)
    left.begin(0, [0.41894, 0.06124, 0.25203], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.close_at(frame=0)
    left.hold(frames=27)
    left.translate([0.05752, -0.03028, -0.00826], turn_deg=[13.05339, -6.82866, 11.92142], frames=14)
    left.hold(frames=93)
    left.translate([-0.05687, 0.02704, 0.01935], turn_deg=[-15.16378, 0.65761, -10.93221], frames=14)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1, relative_to=None)
    right.begin(0, [0.42538, -0.05355, 0.2404], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.translate([0.00334, -0.00726, 0.0006], turn_deg=[-6.80931, -3.90078, -3.11671], frames=15)
    right.translate([0.02273, -0.08716, 0.01486], turn_deg=[-20.69412, 3.24469, -24.55526], frames=6)
    right.translate([0.00353, -0.04017, -0.03708], turn_deg=[1.09539, 16.38615, -9.67943], frames=6)
    right.close_at(frame=36)
    right.translate([0.05178, 0.08713, 0.10039], turn_deg=[6.63733, -10.63105, 23.24358], frames=9)
    right.translate([0.02456, 0.04648, 0.00059], turn_deg=[-19.94568, 3.7322, 11.95996], frames=5)
    right.translate([-0.00992, 0.02504, -0.01599], turn_deg=[-6.48225, 10.91366, 5.34884], frames=22)
    right.open_at(frame=69)
    right.translate([0.02389, -0.03395, -0.00724], turn_deg=[-21.99154, -12.66195, -9.21633], frames=8)
    right.translate([-0.01775, 0.03126, 0.01848], turn_deg=[23.78819, 10.35337, 7.13475], frames=9)
    right.translate([0.03153, -0.01564, 0.00082], turn_deg=[-23.36897, -23.80164, -6.00585], frames=10)
    right.translate([-0.02233, 0.0159, -0.00875], turn_deg=[13.84788, 19.78603, 5.77689], frames=8)
    right.translate([0.02268, -0.01018, 0.02056], turn_deg=[-14.3062, -24.79483, -4.69644], frames=6)
    right.close_at(frame=107)
    right.translate([-0.02896, 0.01172, -0.01917], turn_deg=[13.96067, 28.02441, 2.53128], frames=6)
    right.turn(rotvec_deg=[5.69098, -10.20188, -1.88157], drift_m=[0.01194, -0.00866, -0.0093], frames=22)
    right.open_at(frame=140)
    right.translate([-0.09926, -0.05477, -0.07513], turn_deg=[45.30632, -1.19768, -7.51813], frames=16)

    run_together({'left': left, 'right': right}, frame_count=149, step=advance_frame)

perform()
