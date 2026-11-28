from motion_plan import ArmPlan, run_together

def perform():

    right = ArmPlan(goto_pose, open_gripper, close_gripper, relative_to=None)
    right.begin(0, [0.4559, 0.01279, 0.2646], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.close_at(frame=0)
    right.translate([0.02231, -0.02976, 0.0099], turn_deg=[26.91416, 17.76444, -9.3249], frames=15)
    right.lift(meters=0.08974, drift_xy=[0.01227, 0.03057], turn_deg=[-8.08421, -7.31557, 10.59172], frames=8)
    right.lower(meters=0.06588, drift_xy=[-0.02069, 0.04519], turn_deg=[-64.69973, -2.30024, 17.37301], frames=6)
    right.lower(meters=0.05785, drift_xy=[-0.00447, 0.01217], turn_deg=[-8.23169, 0.05593, -0.45852], frames=11)
    right.lift(meters=0.03624, drift_xy=[0.01221, -0.01382], turn_deg=[-5.73905, 0.45364, -1.50879], frames=3)
    right.lift(meters=0.12895, drift_xy=[0.08587, -0.07183], turn_deg=[1.64167, -10.62959, -20.60092], frames=6)
    right.translate([0.04644, -0.06317, -0.02312], turn_deg=[-5.75665, 7.94553, -16.42288], frames=7)
    right.translate([-0.02736, 0.02675, 0.01398], turn_deg=[3.47216, -3.99876, 7.22842], frames=12)
    right.lower(meters=0.13659, drift_xy=[-0.11134, 0.06277], turn_deg=[39.2201, -10.65389, 23.98685], frames=12)
    right.turn(rotvec_deg=[23.38709, -0.24037, -5.27435], drift_m=[-0.00339, -0.01257, -0.00879], frames=8)

    run_together({'right': right}, frame_count=89, step=advance_frame)

perform()
