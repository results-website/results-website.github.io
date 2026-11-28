from motion_plan import ArmPlan, run_together

def perform():

    right = ArmPlan(goto_pose, open_gripper, close_gripper, relative_to=None)
    right.begin(0, [0.47828, -0.01674, 0.32471], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.close_at(frame=0)
    right.translate([-0.01559, 0.07048, -0.05289], turn_deg=[-44.27993, 23.42488, 17.17523], frames=14)
    right.lower(meters=0.01518, drift_xy=[0.00767, 0.0074], turn_deg=[-9.04867, -2.13532, 1.02579], frames=9)
    right.translate([0.04379, -0.04742, 0.0225], turn_deg=[28.86122, 14.97401, -15.19569], frames=9)
    right.lower(meters=0.03373, drift_xy=[0.00399, 0.00033], turn_deg=[-45.15576, -22.06379, 9.61684], frames=17)
    right.translate([0.00667, -0.00432, 0.0047], turn_deg=[5.60175, 1.73765, -3.86248], frames=12)
    right.translate([-0.02686, -0.05022, 0.04029], turn_deg=[45.82099, -1.42574, -5.41072], frames=8)
    right.lower(meters=0.03889, drift_xy=[-0.01874, 0.0014], turn_deg=[-8.95061, -8.15266, 2.29936], frames=27)
    right.translate([-0.00162, 0.0202, -0.0085], turn_deg=[-40.21241, 6.01731, 5.30001], frames=11)
    right.translate([-0.00413, -0.01464, -0.01223], turn_deg=[18.3415, -4.36435, -1.3385], frames=7)
    right.translate([0.02406, -0.00379, 0.01774], turn_deg=[-16.02561, 21.74438, -1.82019], frames=12)
    right.lift(meters=0.07455, drift_xy=[0.0257, 0.0043], turn_deg=[43.05249, -6.97662, -15.58305], frames=6)
    right.translate([-0.04588, 0.07543, -0.00999], turn_deg=[7.46777, 3.0851, 9.98922], frames=9)
    right.lower(meters=0.04548, drift_xy=[-0.01002, 0.0133], turn_deg=[-29.21923, -10.09245, 8.24814], frames=16)

    run_together({'right': right}, frame_count=158, step=advance_frame)

perform()
