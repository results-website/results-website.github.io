from motion_plan import ArmPlan, run_together

def perform():

    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0, relative_to=None)
    left.begin(0, [0.48669, 0.1015, 0.25257], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.open_at(frame=0)
    left.hold(frames=25)
    left.translate([-0.04859, -0.11565, 0.01961], turn_deg=[-2.63884, -8.35401, -27.19805], frames=9)
    left.translate([-0.02354, -0.01503, -0.02854], turn_deg=[9.37961, 5.9514, -3.06987], frames=6)
    left.translate([0.00381, 0.01226, -0.01027], turn_deg=[3.46071, 1.11758, 1.16711], frames=10)
    left.translate([0.04398, 0.04489, 0.02861], turn_deg=[-9.25081, -5.80221, -1.9156], frames=10)
    left.translate([0.01282, -0.04232, 0.01751], turn_deg=[-5.48839, -6.73953, -11.88729], frames=9)
    left.lower(meters=0.03017, drift_xy=[0.00809, 0.00074], turn_deg=[13.80004, 3.45424, 5.56276], frames=5)
    left.translate([-0.03141, 0.04319, -0.00281], turn_deg=[-0.86537, 2.69548, 12.0744], frames=11)
    left.close_at(frame=99)
    left.translate([0.01747, 0.07261, 0.04337], turn_deg=[-24.4664, -3.25913, 7.32291], frames=17)
    left.translate([0.01362, 0.03514, 0.01736], turn_deg=[-2.99857, -7.95732, 12.62831], frames=90)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1, relative_to=None)
    right.begin(0, [0.40352, -0.2671, 0.33842], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.close_at(frame=0)
    right.translate([0.00419, 0.00067, -0.00871], turn_deg=[-3.02288, 3.04919, -4.3709], frames=9)
    right.translate([0.0793, 0.089, -0.06191], turn_deg=[-25.25956, 20.52697, 12.645], frames=17)
    right.open_at(frame=27)
    right.translate([-0.05119, 0.09012, 0.00742], turn_deg=[18.62223, 3.8319, 14.40813], frames=14)
    right.translate([-0.00629, 0.02937, -0.01762], turn_deg=[-16.97461, -2.08919, 3.89901], frames=4)
    right.translate([0.03042, 0.06728, 0.00425], turn_deg=[-4.18471, -2.92827, 4.53976], frames=15)
    right.translate([-0.06626, -0.04009, 0.02266], turn_deg=[-0.33188, -4.48426, 5.87914], frames=9)
    right.translate([-0.02495, 0.02975, -0.03572], turn_deg=[-16.39912, 1.79818, 19.79863], frames=6)
    right.translate([0.05519, 0.02995, 0.01753], turn_deg=[13.03976, -1.22322, -4.93583], frames=20)
    right.translate([0.03628, -0.03447, 0.0219], turn_deg=[9.18108, -6.37952, -7.72341], frames=6)
    right.translate([0.03083, -0.04246, 0.00147], turn_deg=[7.42482, 6.16663, -12.43605], frames=17)
    right.lift(meters=0.03276, drift_xy=[0.00297, -0.01544], turn_deg=[6.2319, -12.58066, -5.55066], frames=75)

    run_together({'left': left, 'right': right}, frame_count=193, step=advance_frame)

perform()
