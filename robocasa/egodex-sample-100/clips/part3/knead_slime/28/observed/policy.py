from motion_plan import ArmPlan, run_together

def perform():

    left = ArmPlan(goto_pose, open_gripper, close_gripper, relative_to=None)
    left.begin(0, [0.48151, 0.00593, 0.33647], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.close_at(frame=0)
    left.open_at(frame=6)
    left.translate([-0.03061, 0.01348, -0.03407], turn_deg=[12.42059, 6.45714, -12.59511], frames=13)
    left.close_at(frame=15)
    left.translate([0.05394, -0.0177, 0.0158], turn_deg=[11.47386, -7.50488, 9.33944], frames=20)
    left.translate([0.00116, 0.02168, 0.00435], turn_deg=[-30.93212, 6.50975, 2.68493], frames=14)
    left.translate([-0.00212, -0.01965, -0.00917], turn_deg=[32.79463, -8.64774, 0.23973], frames=21)
    left.turn(rotvec_deg=[-46.63379, 17.37253, -6.42139], drift_m=[-0.00809, -0.00351, 0.01279], frames=22)
    left.open_at(frame=96)
    left.lower(meters=0.01911, drift_xy=[0.01284, -0.01041], turn_deg=[40.34303, -13.57962, 2.1416], frames=9)
    left.close_at(frame=107)
    left.turn(rotvec_deg=[5.78634, -8.11232, 0.98936], drift_m=[0.00374, -0.01351, 0.01009], frames=10)
    left.turn(rotvec_deg=[-41.99758, 22.67764, -5.81568], drift_m=[-0.00674, 0.00458, 0.00243], frames=24)
    left.lift(meters=0.01781, drift_xy=[-0.00053, 0.01179], turn_deg=[4.16301, -11.55237, 3.36548], frames=35)
    left.translate([-0.0164, -0.02275, -0.01656], turn_deg=[12.24369, -1.67103, -9.70085], frames=5)
    left.open_at(frame=177)
    left.lower(meters=0.06447, drift_xy=[-0.03528, 0.00432], turn_deg=[40.56495, 3.33055, -9.2473], frames=6)
    left.translate([-0.00371, 0.01853, -0.01818], turn_deg=[14.34301, -0.59305, 2.50079], frames=11)
    left.translate([-0.05704, 0.02888, 0.01621], turn_deg=[2.40785, 1.77608, 0.12817], frames=48)
    left.lift(meters=0.0394, drift_xy=[0.03165, -0.0151], turn_deg=[-31.55204, -13.47968, 5.15319], frames=12)
    left.lower(meters=0.03688, drift_xy=[-0.00427, 0.00898], turn_deg=[14.37387, 9.49692, 0.74138], frames=8)
    left.translate([-0.00708, -0.01663, -0.00489], turn_deg=[22.94555, -3.04612, -9.81742], frames=29)
    left.lift(meters=0.03692, drift_xy=[0.00753, -0.00557], turn_deg=[-30.77393, -10.36803, 3.26539], frames=12)

    run_together({'left': left}, frame_count=300, step=advance_frame)

perform()
