from motion_plan import ArmPlan, run_together

def perform():

    right = ArmPlan(goto_pose, open_gripper, close_gripper, relative_to=None)
    right.begin(0, [0.40446, 0.01284, 0.23643], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.close_at(frame=5)
    right.lift(meters=0.02512, drift_xy=[0.00239, -0.00301], turn_deg=[5.39254, -7.83857, -1.10537], frames=7)
    right.translate([0.04127, -0.05988, 0.02994], turn_deg=[1.30391, -7.0606, -24.0502], frames=6)
    right.open_at(frame=15)
    right.translate([0.01804, -0.0381, -0.03521], turn_deg=[2.48272, 17.18293, -9.75958], frames=6)
    right.hold(frames=8)
    right.lift(meters=0.13714, drift_xy=[0.03294, -0.00885], turn_deg=[16.26482, -13.39315, -6.11566], frames=9)
    right.translate([0.02739, 0.13993, 0.02717], turn_deg=[-7.66733, -0.19489, 20.58018], frames=7)
    right.translate([0.03749, 0.05997, -0.0564], turn_deg=[-19.94591, 11.56229, 3.29005], frames=8)
    right.translate([-0.01555, -0.01171, -0.01152], turn_deg=[-0.97746, 8.40235, 7.35296], frames=5)
    right.translate([-0.04138, -0.09324, 0.04113], turn_deg=[10.27381, -19.03005, -5.51807], frames=8)

    run_together({'right': right}, frame_count=65, step=advance_frame)

perform()
