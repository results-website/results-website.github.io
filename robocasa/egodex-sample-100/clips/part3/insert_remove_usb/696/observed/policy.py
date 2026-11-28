from motion_plan import ArmPlan, run_together

def perform():

    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0, relative_to=None)
    left.begin(0, [0.37805, 0.09606, 0.2756], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.close_at(frame=0)
    left.translate([0.015, -0.01355, 0.01664], turn_deg=[4.57395, -9.46473, 3.65262], frames=19)
    left.translate([0.05961, -0.05583, -0.02633], turn_deg=[21.25479, -31.38961, 6.11205], frames=9)
    left.translate([0.01931, -0.03162, -0.01674], turn_deg=[-1.87485, -5.02239, 1.78876], frames=9)
    left.translate([0.01367, 0.00912, -0.00331], turn_deg=[-6.23757, 5.24061, 2.82187], frames=182)
    left.hold(frames=10)
    left.open_at(frame=230)
    left.lift(meters=0.04386, drift_xy=[-0.02356, 0.02839], turn_deg=[-3.88579, 1.21598, 0.96745], frames=7)
    left.translate([-0.10016, 0.03643, -0.02246], turn_deg=[-11.67836, 37.08897, -14.69253], frames=12)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1, relative_to=None)
    right.begin(0, [0.3722, -0.08682, 0.25083], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.close_at(frame=0)
    right.hold(frames=14)
    right.translate([0.07602, 0.01314, 0.07347], turn_deg=[-19.10237, -22.34903, -6.12108], frames=10)
    right.translate([0.08327, 0.0527, -0.08451], turn_deg=[-37.9122, -6.66461, 4.00023], frames=12)
    right.translate([0.0111, 0.00489, -0.00382], turn_deg=[-0.08199, -4.43457, -2.07152], frames=13)
    right.lift(meters=0.049, drift_xy=[-0.01927, -0.01393], turn_deg=[33.54165, 21.40134, -8.19746], frames=6)
    right.translate([-0.02305, -0.00876, -0.00641], turn_deg=[11.45534, 10.10361, 2.65739], frames=6)
    right.turn(rotvec_deg=[-9.20151, -10.7832, 1.20221], drift_m=[-0.00088, 0.00199, -0.01245], frames=45)
    right.lift(meters=0.03546, drift_xy=[-0.02935, 0.01418], turn_deg=[-9.37395, -24.14245, -2.28575], frames=7)
    right.translate([-0.03486, 0.02558, -0.00045], turn_deg=[0.03488, -3.45117, 7.20629], frames=3)
    right.lower(meters=0.05947, drift_xy=[-0.02777, 0.01805], turn_deg=[-17.2052, 10.27025, 7.76105], frames=4)
    right.lower(meters=0.01405, drift_xy=[0.00688, -0.00434], turn_deg=[-3.33874, -2.40687, 0.16686], frames=12)
    right.lift(meters=0.06033, drift_xy=[0.04941, -0.01664], turn_deg=[7.83853, -7.14665, -6.93041], frames=11)
    right.lower(meters=0.03191, drift_xy=[0.02156, -0.00087], turn_deg=[-25.2553, -1.43698, -14.92716], frames=84)
    right.translate([-0.06949, -0.05472, 0.04646], turn_deg=[20.77968, -7.02021, 8.73762], frames=11)
    right.translate([-0.0616, -0.03158, -0.02742], turn_deg=[48.31444, 46.62532, 6.58942], frames=10)

    run_together({'left': left, 'right': right}, frame_count=249, step=advance_frame)

perform()
