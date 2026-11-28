from motion_plan import ArmPlan, run_together

def perform():

    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0, relative_to=None)
    left.begin(0, [0.56682, 0.17842, 0.21172], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.translate([-0.00042, -0.01002, 0.00799], turn_deg=[-4.32529, -1.16857, -1.75087], frames=3)
    left.open_at(frame=5)
    left.translate([-0.0239, -0.09578, 0.09721], turn_deg=[-17.80111, -18.57377, -16.04296], frames=9)
    left.lift(meters=0.01586, drift_xy=[0.01112, -0.00268], turn_deg=[-3.98579, -8.43044, 6.02559], frames=17)
    left.translate([-0.08753, -0.06962, 0.03378], turn_deg=[-24.46003, 8.89841, -47.95064], frames=16)
    left.translate([0.01301, 0.00819, 0.00424], turn_deg=[-4.1952, -0.68609, 8.36512], frames=10)
    left.lower(meters=0.10616, drift_xy=[-0.04269, -0.04785], turn_deg=[38.43969, 1.27579, -15.27459], frames=8)
    left.lower(meters=0.02535, drift_xy=[-0.00453, -0.00209], turn_deg=[9.12466, -4.38826, -1.73762], frames=5)
    left.translate([0.09993, 0.08395, 0.04676], turn_deg=[-4.498, -18.3241, 31.4515], frames=13)
    left.translate([0.02644, 0.03393, -0.01227], turn_deg=[0.44913, 1.74734, 8.21978], frames=10)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1, relative_to=None)
    right.begin(0, [0.47305, 0.00156, 0.28806], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.close_at(frame=9)
    right.open_at(frame=35)
    right.translate([0.01785, -0.01685, 0.00582], turn_deg=[1.99269, -1.37851, -9.88956], frames=35)
    right.translate([-0.03548, 0.00884, 0.03021], turn_deg=[24.93326, 19.91408, 23.19372], frames=13)
    right.translate([0.08888, -0.13515, -0.04361], turn_deg=[-12.78892, 1.91751, -43.41417], frames=15)
    right.translate([-0.03917, -0.05465, -0.01362], turn_deg=[-25.62206, 19.79832, -15.57693], frames=11)
    right.translate([-0.03041, 0.03898, 0.02607], turn_deg=[2.01937, -7.362, 7.57338], frames=4)
    right.translate([-0.09542, 0.14622, 0.00851], turn_deg=[14.21454, -4.22744, 48.33197], frames=4)
    right.translate([-0.07056, 0.06985, -0.01556], turn_deg=[7.97953, 8.32306, 24.5855], frames=3)
    right.lower(meters=0.01786, drift_xy=[-0.00499, -0.01031], turn_deg=[-8.45047, 2.84821, 2.83645], frames=6)

    run_together({'left': left, 'right': right}, frame_count=92, step=advance_frame)

perform()
