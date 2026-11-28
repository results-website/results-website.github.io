from motion_plan import ArmPlan, run_together

def perform():

    left = ArmPlan(goto_pose, open_gripper, close_gripper, relative_to=None)
    # A pinch followed by a lift suggests a candidate grasp location.
    left_site, _ = sample_grasp_pose('left pinch site')
    left.begin(0, left_site + [0.11955, 0.10964, 0.01964], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.open_at(frame=2)
    left.translate([-0.01145, -0.01829, 0.00034], turn_deg=[16.31658, -7.77828, -1.88516], frames=4)
    left.translate([-0.04008, -0.03683, 0.04493], turn_deg=[6.08934, -14.37385, -7.03574], frames=4)
    left.translate([-0.05124, -0.04418, -0.01579], turn_deg=[39.70446, -27.45301, -8.49335], frames=4)
    left.close_at(frame=19)
    left.lower(meters=0.05058, drift_xy=[-0.01692, -0.01011], turn_deg=[33.59933, -52.09673, -4.09127], frames=8)
    left.lower(meters=0.0304, drift_xy=[0.00431, -3e-05], turn_deg=[13.313, -25.87762, 2.28711], frames=13)
    left.lift(meters=0.01977, drift_xy=[-0.00251, 0.00125], turn_deg=[-4.59937, 9.3326, 3.27904], frames=7)
    left.lift(meters=0.07077, drift_xy=[0.06511, 0.01486], turn_deg=[-49.96199, 52.91901, 20.89506], frames=9)
    left.translate([0.05258, 0.04453, -0.0242], turn_deg=[-13.19746, 22.44003, 16.57064], frames=4)
    left.lower(meters=0.0597, drift_xy=[0.00336, 0.03353], turn_deg=[-0.94475, 19.09891, 1.47796], frames=5)
    left.translate([-0.01466, 0.00898, -0.01377], turn_deg=[7.52993, -6.56915, -9.62925], frames=7)
    left.translate([-0.08197, -0.10305, 0.08417], turn_deg=[-5.20399, -14.93588, -18.11849], frames=9)
    left.translate([-0.01228, -0.03236, -0.0319], turn_deg=[14.22033, -1.12503, -5.05828], frames=8)
    left.translate([0.00644, 0.0103, -0.00137], turn_deg=[6.07983, -3.85124, 1.69577], frames=4)
    left.translate([-0.00136, 0.05201, 0.04837], turn_deg=[-10.88203, -4.28045, 5.72452], frames=6)
    left.lower(meters=0.06562, drift_xy=[-0.01242, 0.02772], turn_deg=[12.74536, 22.17817, -1.37302], frames=6)
    left.turn(rotvec_deg=[0.50846, 12.05615, -3.63052], drift_m=[-0.00959, 0.00758, -0.00492], frames=5)
    left.translate([0.0773, 0.03671, 0.04541], turn_deg=[-33.78797, -10.68534, 20.71971], frames=6)
    left.translate([0.05954, 0.07678, -0.03274], turn_deg=[-36.34338, 0.25823, 30.85296], frames=5)
    left.translate([0.00013, -0.00236, -0.00358], turn_deg=[6.12365, -2.24664, -3.64596], frames=9)

    run_together({'left': left}, frame_count=124, step=advance_frame)

perform()
