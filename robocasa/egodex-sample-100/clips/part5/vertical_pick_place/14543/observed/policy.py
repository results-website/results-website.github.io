from motion_plan import ArmPlan, run_together

def perform():

    right = ArmPlan(goto_pose, open_gripper, close_gripper, relative_to=None)
    right.begin(0, [0.48004, -0.12197, 0.25707], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.close_at(frame=0)
    right.translate([-0.00298, 0.00995, 0.00111], turn_deg=[-1.33014, -1.32993, 1.31917], frames=6)
    right.open_at(frame=9)
    right.translate([-0.04277, 0.11253, 0.00766], turn_deg=[-17.33523, -11.08244, 20.74115], frames=11)
    right.lower(meters=0.02907, drift_xy=[0.00286, 0.02556], turn_deg=[-23.43326, 8.33156, 5.03992], frames=7)
    right.lift(meters=0.02133, drift_xy=[0.00987, 0.00733], turn_deg=[0.52945, -0.66464, 1.3817], frames=3)
    right.lift(meters=0.11425, drift_xy=[0.04569, 0.00378], turn_deg=[21.11485, -9.85671, -3.83207], frames=6)
    right.close_at(frame=34)
    right.translate([0.06229, -0.02554, 0.03182], turn_deg=[7.7246, -7.94421, -12.76216], frames=5)
    right.translate([0.00754, -0.0197, -0.01021], turn_deg=[1.64926, -2.2939, -1.61383], frames=8)
    right.translate([-0.06328, 0.01294, -0.03796], turn_deg=[-3.39401, 1.22322, 13.7937], frames=7)

    run_together({'right': right}, frame_count=54, step=advance_frame)

perform()
