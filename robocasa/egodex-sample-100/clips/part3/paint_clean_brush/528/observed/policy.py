from motion_plan import ArmPlan, run_together

def perform():

    right = ArmPlan(goto_pose, open_gripper, close_gripper, relative_to=None)
    right.begin(0, [0.46168, -0.34111, 0.29269], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.close_at(frame=13)
    right.hold(frames=23)
    right.translate([0.06167, 0.02303, 0.04099], turn_deg=[-17.32925, -8.39967, -3.55112], frames=14)
    right.translate([-0.0474, -0.08079, 0.01175], turn_deg=[12.13482, -8.30902, -3.75002], frames=10)
    right.translate([-0.00106, -0.05664, -0.03214], turn_deg=[-0.30391, 8.27721, -2.89436], frames=7)
    right.lower(meters=0.05084, drift_xy=[0.04162, 0.02493], turn_deg=[-21.98216, 34.2269, 6.13752], frames=15)
    right.lower(meters=0.01435, drift_xy=[0.00324, -0.00082], turn_deg=[-3.80963, 4.98814, 0.11072], frames=20)
    right.translate([-8e-05, -0.00522, -0.00753], turn_deg=[-4.33941, 1.5248, -2.74058], frames=109)
    right.lift(meters=0.02849, drift_xy=[-0.01831, -0.01456], turn_deg=[4.20874, -16.22286, -9.53554], frames=8)
    right.translate([-0.01858, 0.02739, 0.02758], turn_deg=[25.46103, -27.27658, 4.59641], frames=8)
    right.translate([0.00199, 0.13442, 0.0146], turn_deg=[-4.04567, -3.23299, 25.7822], frames=10)
    right.translate([-0.02536, 0.08732, 0.00902], turn_deg=[13.14851, -6.89515, 11.17891], frames=13)
    right.translate([0.01769, 0.17811, 0.00961], turn_deg=[-37.90858, 2.39406, 25.82643], frames=13)
    right.lower(meters=0.06268, drift_xy=[0.00089, 0.02733], turn_deg=[-31.44491, -2.78212, 1.86553], frames=11)
    right.translate([0.0005, 0.00381, -0.01022], turn_deg=[-3.69606, 1.00396, 0.54314], frames=27)
    right.lower(meters=0.01482, drift_xy=[-0.00043, 0.00319], turn_deg=[-4.13797, 1.3542, 1.48164], frames=153)
    right.lift(meters=0.0312, drift_xy=[0.00672, -0.01765], turn_deg=[11.56864, -9.9141, -7.30236], frames=63)
    right.translate([-0.01997, 0.02779, -0.02553], turn_deg=[-11.25354, 6.60109, 15.21753], frames=39)
    right.translate([0.01153, -0.01155, -0.00506], turn_deg=[-2.82018, -0.96688, -6.32501], frames=217)
    right.translate([0.01564, -0.04261, 0.04154], turn_deg=[22.78429, -4.23941, -13.75844], frames=8)
    right.translate([-0.00121, -0.13734, 0.04489], turn_deg=[47.06748, -3.5034, -15.23825], frames=14)
    right.hold(frames=25)
    right.translate([-0.03094, -0.04237, 0.0124], turn_deg=[-4.36611, -3.10404, -8.47226], frames=8)

    run_together({'right': right}, frame_count=816, step=advance_frame)

perform()
