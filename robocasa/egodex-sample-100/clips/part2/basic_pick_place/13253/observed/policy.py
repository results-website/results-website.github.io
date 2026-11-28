from motion_plan import ArmPlan, run_together

def perform():

    right = ArmPlan(goto_pose, open_gripper, close_gripper, relative_to=None)
    right.begin(0, [0.41633, -0.00155, 0.27268], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.hold(frames=12)
    right.translate([0.03917, -0.03927, 0.04178], turn_deg=[-29.42041, 8.8753, -10.68741], frames=7)
    right.lower(meters=0.08472, drift_xy=[0.02492, -0.03663], turn_deg=[-19.40841, 38.69233, -7.20886], frames=9)
    right.close_at(frame=32)
    right.translate([0.00723, 0.00512, 0.00342], turn_deg=[-1.73066, -2.6426, 3.39007], frames=4)
    right.translate([0.01482, 0.07131, 0.05961], turn_deg=[-1.82172, -9.62023, 13.75528], frames=5)
    right.translate([-0.00072, 0.18401, 0.0653], turn_deg=[-3.38554, -7.41363, 26.60904], frames=4)
    right.translate([-0.0072, 0.10444, -0.00971], turn_deg=[-3.90405, 3.05125, 10.31536], frames=3)
    right.translate([0.00703, 0.05694, -0.05796], turn_deg=[-10.59988, 6.38491, 0.53698], frames=6)
    right.lower(meters=0.04352, drift_xy=[0.00649, 0.00698], turn_deg=[-1.23601, 4.06526, -1.18535], frames=10)
    right.translate([0.00164, -0.02264, 0.01419], turn_deg=[3.45565, -0.25077, -2.72048], frames=5)
    right.translate([-0.03434, -0.11012, 0.07375], turn_deg=[21.0836, -7.72771, -1.4291], frames=6)
    right.translate([-0.00586, -0.1387, 0.01541], turn_deg=[28.87422, -10.42362, -16.68557], frames=4)
    right.translate([-0.01551, -0.18156, -0.08022], turn_deg=[25.23248, 3.39082, -25.34255], frames=6)

    run_together({'right': right}, frame_count=82, step=advance_frame)

perform()
