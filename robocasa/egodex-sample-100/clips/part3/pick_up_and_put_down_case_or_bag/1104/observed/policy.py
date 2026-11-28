from motion_plan import ArmPlan, run_together

def perform():

    right = ArmPlan(goto_pose, open_gripper, close_gripper, relative_to=None)
    right.begin(0, [0.50844, -0.02643, 0.24251], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.close_at(frame=0)
    right.hold(frames=13)
    right.translate([-0.06754, 0.01624, 0.03787], turn_deg=[12.86089, -4.85238, 10.54841], frames=10)
    right.lower(meters=0.03454, drift_xy=[-0.01334, -0.00398], turn_deg=[-4.04179, 11.08963, 0.95714], frames=7)
    right.hold(frames=23)
    right.translate([0.04543, -0.00609, 0.03173], turn_deg=[-1.29842, -14.57441, -8.74197], frames=9)
    right.translate([0.04245, 0.00816, -0.01435], turn_deg=[-3.09972, 5.88411, -4.96121], frames=12)
    right.lift(meters=0.08732, drift_xy=[0.00698, -0.02447], turn_deg=[2.06242, -26.16353, -5.1728], frames=13)
    right.lift(meters=0.24764, drift_xy=[-0.05791, 0.03346], turn_deg=[-2.02517, -40.68393, 6.49257], frames=21)
    right.lift(meters=0.02488, drift_xy=[-0.01763, 0.00178], turn_deg=[-0.20153, -2.90466, -0.2455], frames=11)
    right.lower(meters=0.01745, drift_xy=[0.00568, -0.00485], turn_deg=[-0.13146, 0.6132, 0.07657], frames=15)
    right.lower(meters=0.16742, drift_xy=[0.05534, 0.02372], turn_deg=[-3.84903, 20.99009, 3.08612], frames=16)
    right.translate([-0.06845, -0.00247, -0.05082], turn_deg=[0.156, 0.20508, -1.79954], frames=32)
    right.lower(meters=0.14232, drift_xy=[0.07032, -0.00573], turn_deg=[-10.95352, 47.31213, 0.83381], frames=15)
    right.translate([-0.05003, -0.00872, 0.04045], turn_deg=[15.17658, -6.38243, 3.78651], frames=11)
    right.lower(meters=0.04303, drift_xy=[-0.02038, -0.0083], turn_deg=[-6.27687, 17.25725, -0.52966], frames=7)
    right.hold(frames=20)
    right.translate([0.04268, 0.00419, 0.03573], turn_deg=[2.63578, -16.5686, -4.24682], frames=9)
    right.translate([0.0438, 0.02, -0.01215], turn_deg=[-2.76723, 3.06733, -0.68807], frames=11)
    right.lift(meters=0.07081, drift_xy=[0.00797, -0.00837], turn_deg=[0.88859, -18.93941, -3.83551], frames=12)
    right.lift(meters=0.10839, drift_xy=[0.00498, 0.0028], turn_deg=[1.6709, -13.62499, -0.17444], frames=7)
    right.lift(meters=0.15532, drift_xy=[-0.08073, 0.01209], turn_deg=[-0.89901, -18.45182, 1.81754], frames=12)
    right.lift(meters=0.03467, drift_xy=[-0.02842, -0.00068], turn_deg=[-0.28871, -4.91141, -0.69412], frames=13)

    run_together({'right': right}, frame_count=300, step=advance_frame)

perform()
