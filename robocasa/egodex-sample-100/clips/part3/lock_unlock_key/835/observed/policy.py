from motion_plan import ArmPlan, run_together

def perform():

    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0, relative_to=None)
    left.begin(0, [0.50905, 0.0474, 0.25552], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.close_at(frame=0)
    left.translate([-0.04716, 0.00611, -0.0074], turn_deg=[3.75579, 8.27349, -17.81732], frames=13)
    left.open_at(frame=14)
    left.lower(meters=0.01445, drift_xy=[-0.00884, 0.00537], turn_deg=[7.85433, -3.59326, -2.34774], frames=24)
    left.lift(meters=0.06029, drift_xy=[0.02807, -0.0374], turn_deg=[-29.88475, -6.16308, 13.82819], frames=20)
    left.lift(meters=0.03196, drift_xy=[0.00328, -0.00953], turn_deg=[-11.26008, -37.59461, 9.33342], frames=55)
    left.translate([0.02564, 0.01568, -0.00785], turn_deg=[3.53552, 20.47007, 3.53576], frames=24)
    left.lower(meters=0.05872, drift_xy=[-0.04384, 0.00033], turn_deg=[20.48358, 21.5344, -14.31592], frames=17)
    left.translate([0.01718, 0.00242, -0.00621], turn_deg=[2.43128, -0.54058, 8.73957], frames=6)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1, relative_to=None)
    right.begin(0, [0.50776, -0.05316, 0.33454], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.close_at(frame=0)
    right.lower(meters=0.06563, drift_xy=[-0.03717, 0.02324], turn_deg=[-24.33874, 21.32874, 20.49032], frames=16)
    right.translate([0.01767, -0.01986, -0.02071], turn_deg=[-17.56577, -10.67254, -4.54672], frames=27)
    right.lift(meters=0.04729, drift_xy=[-0.00165, 0.01778], turn_deg=[30.27361, 13.53861, -5.75469], frames=8)
    right.lift(meters=0.03027, drift_xy=[-0.01287, 0.01222], turn_deg=[13.73427, -2.27066, 0.77856], frames=13)
    right.lower(meters=0.02417, drift_xy=[0.00431, 0.00412], turn_deg=[-8.83172, 6.01051, -7.57567], frames=37)
    right.turn(rotvec_deg=[28.74242, 50.63237, 7.02087], drift_m=[-0.00897, 0.00319, 0.00537], frames=8)
    right.turn(rotvec_deg=[-18.50753, -44.67933, -4.12759], drift_m=[0.00605, -0.00252, 0.0031], frames=8)
    right.translate([0.00313, -0.0015, 0.00015], turn_deg=[-3.35444, -6.72472, -1.83063], frames=13)
    right.translate([0.0336, -0.03548, 0.02659], turn_deg=[5.79991, -9.27133, -10.10568], frames=8)
    right.lower(meters=0.05524, drift_xy=[-0.03723, 0.02389], turn_deg=[-17.69967, 7.47178, 22.29762], frames=14)
    right.turn(rotvec_deg=[-5.83103, -7.31997, -5.80393], drift_m=[0.01202, -0.00509, -0.01008], frames=7)

    run_together({'left': left, 'right': right}, frame_count=160, step=advance_frame)

perform()
