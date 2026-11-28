from motion_plan import ArmPlan, run_together

def perform():

    right = ArmPlan(goto_pose, open_gripper, close_gripper, relative_to=None)
    right.begin(0, [0.22068, 0.07971, 0.28037], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=3)
    right.translate([0.15292, -0.05466, 0.02117], turn_deg=[-0.18647, -6.66861, -26.32145], frames=7)
    right.translate([0.08397, -0.02463, -0.04511], turn_deg=[-2.1746, -1.51143, -11.09338], frames=5)
    right.translate([0.01711, 0.00567, -0.00446], turn_deg=[12.32892, 1.57608, -3.42595], frames=6)
    right.translate([0.09666, -0.0224, 0.06235], turn_deg=[2.74948, -9.92761, -14.18438], frames=10)
    right.lower(meters=0.03879, drift_xy=[0.01195, 0.00462], turn_deg=[-1.03864, 5.05756, 0.71222], frames=6)
    right.lift(meters=0.0407, drift_xy=[-0.02177, -0.00746], turn_deg=[-1.80124, -8.47163, 1.098], frames=5)

    run_together({'right': right}, frame_count=40, step=advance_frame)

perform()
