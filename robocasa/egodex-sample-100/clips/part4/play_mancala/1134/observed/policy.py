from motion_plan import ArmPlan, run_together

def perform():

    right = ArmPlan(goto_pose, open_gripper, close_gripper, relative_to=None)
    right.begin(0, [0.49641, 0.0, 0.3557], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.close_at(frame=0)
    right.translate([-0.0159, 0.02111, -0.00796], turn_deg=[-3.03607, 4.25107, 3.31463], frames=13)
    right.translate([-0.00996, 0.1525, -0.05558], turn_deg=[-8.71102, 18.68266, 11.79033], frames=11)
    right.translate([0.02378, 0.04819, -0.03713], turn_deg=[-6.08008, 4.81059, -2.05954], frames=6)
    right.translate([-0.01889, 0.02844, -0.0141], turn_deg=[-9.05167, -19.68345, 1.89743], frames=30)
    right.lift(meters=0.02723, drift_xy=[0.00447, -0.01424], turn_deg=[13.14157, 2.39269, 0.21206], frames=5)
    right.translate([0.0121, -0.07411, 0.05498], turn_deg=[13.12283, -2.66625, -4.71362], frames=4)
    right.translate([0.01687, -0.16963, 0.00998], turn_deg=[6.64636, 1.36535, -17.88822], frames=6)
    right.translate([-0.00859, -0.06704, -0.04386], turn_deg=[-0.58728, 4.51282, -6.64664], frames=5)
    right.translate([-0.0204, -0.01564, -0.00719], turn_deg=[1.35814, 7.38576, 10.09354], frames=35)
    right.translate([-0.03522, 0.08446, -0.01678], turn_deg=[-3.50631, -0.44387, 16.32379], frames=33)

    run_together({'right': right}, frame_count=149, step=advance_frame)

perform()
