from motion_plan import ArmPlan, run_together

def perform():

    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0, relative_to=None)
    left.begin(0, [0.3417, 0.08496, 0.28591], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.close_at(frame=0)
    left.open_at(frame=7)
    left.translate([0.00999, -0.00433, 0.00578], turn_deg=[-0.61437, 0.15373, 2.17514], frames=12)
    left.translate([0.13601, -0.07797, -0.04377], turn_deg=[15.01817, 5.92612, 9.26325], frames=13)
    left.turn(rotvec_deg=[11.22592, -11.32901, 4.57474], drift_m=[0.01467, 0.00491, -0.00637], frames=82)
    left.open_at(frame=109)
    left.translate([-0.00406, 0.00359, 0.00983], turn_deg=[-1.24802, -1.55292, 0.29148], frames=5)
    left.lift(meters=0.12197, drift_xy=[-0.05652, 0.06186], turn_deg=[-21.17033, -15.29463, 2.38789], frames=8)
    left.translate([-0.09634, 0.01465, -0.08636], turn_deg=[3.51311, 25.61029, -25.49053], frames=9)
    left.translate([-0.00925, 0.00125, -0.01149], turn_deg=[0.98039, -3.97899, -3.98566], frames=13)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1, relative_to=None)
    right.begin(0, [0.319, -0.07238, 0.26602], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.translate([0.00885, 0.00773, -0.00128], turn_deg=[-8.44552, 3.16666, 4.00521], frames=13)
    right.translate([0.11364, 0.03471, 0.04679], turn_deg=[-23.91312, -20.40137, -11.07849], frames=8)
    right.translate([0.04593, 0.00056, -0.02758], turn_deg=[-2.9738, 2.11152, -7.705], frames=5)
    right.turn(rotvec_deg=[21.93325, 10.5987, 6.85167], drift_m=[0.00225, 0.00474, 0.00053], frames=14)
    right.open_at(frame=45)
    right.turn(rotvec_deg=[-21.81475, -5.69835, -10.43755], drift_m=[-0.00433, -0.00612, -0.00464], frames=8)
    right.translate([-0.01163, 0.02945, 0.01041], turn_deg=[10.59777, -9.22779, 12.75666], frames=19)
    right.translate([-0.01602, -0.01132, -0.009], turn_deg=[-26.14553, -2.48967, -0.78467], frames=19)
    right.lift(meters=0.06447, drift_xy=[0.00954, -0.03333], turn_deg=[10.12175, -13.87032, -5.36589], frames=9)
    right.translate([0.02518, -0.07428, -0.05884], turn_deg=[-10.2659, 19.35381, -6.7386], frames=7)
    right.lower(meters=0.05122, drift_xy=[0.00304, -0.01094], turn_deg=[-3.81125, 11.41725, 0.67537], frames=6)
    right.translate([-0.01768, -0.00203, 0.01036], turn_deg=[-6.84303, 2.44263, 2.57714], frames=7)
    right.lift(meters=0.07539, drift_xy=[-0.04027, 0.02614], turn_deg=[11.08199, -18.56815, 6.35457], frames=5)
    right.translate([-0.06211, 0.03182, 0.01347], turn_deg=[20.474, -0.97135, 11.94062], frames=4)
    right.lower(meters=0.06993, drift_xy=[-0.06372, 0.01157], turn_deg=[17.39675, 25.51397, 7.68581], frames=7)
    right.turn(rotvec_deg=[14.03796, 3.75811, -1.39441], drift_m=[0.00449, -0.00849, 0.00214], frames=11)

    run_together({'left': left, 'right': right}, frame_count=143, step=advance_frame)

perform()
