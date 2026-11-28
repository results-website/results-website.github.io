from motion_plan import ArmPlan, run_together

def perform():

    left = ArmPlan(goto_pose, open_gripper, close_gripper, relative_to=None)
    left.begin(0, [0.48035, 0.10512, 0.41779], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.open_at(frame=3)
    left.lower(meters=0.0254, drift_xy=[0.01288, -0.00795], turn_deg=[5.44928, 9.93556, -0.43042], frames=4)
    left.lower(meters=0.09989, drift_xy=[0.02035, -0.00494], turn_deg=[14.59591, 34.92746, -5.67417], frames=5)
    left.lower(meters=0.02574, drift_xy=[0.01694, 0.01329], turn_deg=[-9.03844, -0.46742, 5.64571], frames=3)
    left.lift(meters=0.06226, drift_xy=[-0.00373, -0.00164], turn_deg=[-16.25237, -17.11348, 2.80405], frames=5)
    left.translate([-0.02862, -0.04379, 0.03797], turn_deg=[7.94828, -10.35249, -6.26159], frames=4)
    left.translate([-0.03856, -0.10559, -0.06208], turn_deg=[34.81024, -3.75982, -14.29838], frames=7)
    left.lower(meters=0.04375, drift_xy=[-0.00676, -0.01398], turn_deg=[21.77143, -5.44303, 0.7872], frames=5)
    left.translate([0.02097, 0.02292, -0.01215], turn_deg=[18.45657, -14.29187, 7.75944], frames=17)
    left.lift(meters=0.05802, drift_xy=[0.02394, 0.05033], turn_deg=[-13.98479, -10.29108, 9.48694], frames=6)
    left.translate([0.01955, 0.05207, 0.02294], turn_deg=[-34.88019, 11.16366, 7.7784], frames=4)

    run_together({'left': left}, frame_count=61, step=advance_frame)

perform()
