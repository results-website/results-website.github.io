from motion_plan import ArmPlan, run_together

def perform():

    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0, relative_to=None)
    left.begin(0, [0.56389, 0.0753, 0.28892], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.open_at(frame=2)
    left.translate([-0.06672, -0.06732, -0.03739], turn_deg=[33.71867, -4.27799, -24.78125], frames=12)
    left.translate([0.01376, 0.00584, -0.00149], turn_deg=[-1.81982, 2.05162, 5.69815], frames=8)
    left.translate([-0.05135, -0.01586, 0.03084], turn_deg=[-11.7841, -5.47025, -22.6452], frames=12)
    left.hold(frames=13)
    left.translate([0.03495, 0.02471, 0.03329], turn_deg=[-16.69312, 1.81217, 15.6673], frames=14)
    left.translate([-0.03199, -0.02201, -0.02931], turn_deg=[17.80519, -14.62278, -7.80419], frames=22)
    left.translate([-0.00649, -0.00232, 0.00722], turn_deg=[-1.32469, -0.91656, -1.21645], frames=26)
    # Measured outward and return strokes in order.
    for offset_m, turn_deg, duration in [
        ([0.05895, 0.04331, 0.03024], [-23.69342, 12.87259, 17.81359], 16),
        ([-0.0309, -0.02764, -0.01748], [11.70008, -4.756, -13.20329], 11),
        ([0.03149, 0.02022, 0.00461], [-5.18111, 5.22845, 13.33953], 15),
        ([-0.06984, -0.03604, 0.00493], [16.08835, -25.71007, -10.44611], 15),
        ([0.08945, 0.05497, -0.00222], [-19.32479, 20.14032, 23.81841], 11),
        ([-0.06074, -0.03605, 0.00417], [1.42238, -2.75061, -28.23096], 18),
    ]:
        left.stroke(offset_m, turn_deg=turn_deg, frames=duration)
    left.translate([0.04858, 0.04659, 0.02164], turn_deg=[-8.96339, 1.86181, 18.56948], frames=7)
    left.lower(meters=0.1117, drift_xy=[0.01036, -0.02295], turn_deg=[46.05241, 17.96796, 1.43037], frames=7)
    left.lift(meters=0.03865, drift_xy=[0.00863, 0.00289], turn_deg=[-19.51471, -7.41226, 2.84091], frames=13)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1, relative_to=None)
    # A pinch followed by a lift suggests a candidate grasp location.
    right_site, _ = sample_grasp_pose('right pinch site')
    right.begin(0, right_site + [0.05741, -0.08433, -0.0178], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=0)
    right.translate([-0.00887, 0.02865, -0.02615], turn_deg=[-11.62762, 6.30436, 8.5327], frames=19)
    right.translate([-0.04806, 0.05235, 0.04728], turn_deg=[1.14843, -5.79981, 11.47348], frames=8)
    right.translate([-0.01325, 0.01871, -0.00506], turn_deg=[-5.19012, 1.46157, 0.84259], frames=5)
    right.lift(meters=0.01911, drift_xy=[-0.00692, -0.00268], turn_deg=[10.15771, 1.96893, 6.57832], frames=10)
    right.close_at(frame=45)
    right.lift(meters=0.03687, drift_xy=[0.00294, -0.02097], turn_deg=[15.41416, -2.3717, -0.00032], frames=4)
    right.translate([0.02497, -0.02965, 0.00335], turn_deg=[-4.97835, -2.67273, -13.77648], frames=3)
    right.lower(meters=0.13152, drift_xy=[0.0817, -0.08684], turn_deg=[-34.80588, 24.11091, -30.41987], frames=6)
    right.translate([0.0048, -0.02158, -0.02141], turn_deg=[1.74058, 4.42452, -5.03138], frames=3)
    right.translate([-0.01234, 0.02843, 0.03045], turn_deg=[5.81885, -5.71108, 6.34523], frames=4)
    right.translate([-0.05211, 0.07829, 0.06427], turn_deg=[23.3862, -6.41707, 29.71781], frames=4)
    right.translate([-0.0433, 0.04945, 0.00347], turn_deg=[-1.7502, 2.99684, 13.57892], frames=4)
    right.turn(rotvec_deg=[1.77419, -12.50951, -6.79896], drift_m=[0.00198, -0.0045, 0.01387], frames=36)
    right.lift(meters=0.04365, drift_xy=[0.01057, -0.03614], turn_deg=[7.73734, -6.89381, -11.06376], frames=8)
    right.lower(meters=0.14742, drift_xy=[0.00178, 0.03473], turn_deg=[-38.38755, 24.61949, 6.11384], frames=9)
    right.open_at(frame=124)
    right.lift(meters=0.08013, drift_xy=[0.00837, -0.01193], turn_deg=[20.81052, -18.7993, -3.23092], frames=6)
    right.close_at(frame=133)
    right.translate([-0.01255, 0.00853, 0.0075], turn_deg=[-6.41379, -1.59898, 5.11893], frames=6)
    right.lift(meters=0.05009, drift_xy=[0.00044, -0.03113], turn_deg=[13.71387, -4.61305, 0.59286], frames=4)
    right.translate([0.01493, -0.02667, -0.01304], turn_deg=[-6.64661, 10.18907, -5.71652], frames=3)
    right.lower(meters=0.10058, drift_xy=[0.02206, -0.02947], turn_deg=[-22.87044, 26.3329, -6.05089], frames=4)
    right.lower(meters=0.02824, drift_xy=[0.00344, -0.01098], turn_deg=[-2.8087, 4.00714, -0.30239], frames=3)
    right.lift(meters=0.03315, drift_xy=[-0.0069, 0.01434], turn_deg=[0.76602, -8.14969, 1.53224], frames=4)
    right.translate([-0.03135, 0.07706, 0.05701], turn_deg=[17.43864, -22.88592, 12.60538], frames=5)
    right.translate([-0.04273, 0.03637, 0.01814], turn_deg=[3.33313, -8.65125, 13.90159], frames=6)
    right.translate([0.03549, -0.05716, 0.0455], turn_deg=[15.59905, 1.21328, -12.72212], frames=6)
    right.lower(meters=0.11861, drift_xy=[0.0605, -0.01998], turn_deg=[-20.04621, 22.87369, -14.62352], frames=6)
    right.lower(meters=0.03338, drift_xy=[0.00214, -0.00337], turn_deg=[-10.01771, 5.93117, -0.60414], frames=3)
    right.open_at(frame=180)
    right.translate([-0.04997, 0.05642, 0.06933], turn_deg=[28.7259, -3.55603, 16.49092], frames=14)
    right.translate([0.0394, -0.11978, 0.09168], turn_deg=[23.54642, -10.41767, -20.17897], frames=12)
    right.translate([0.01495, -0.03697, -0.02879], turn_deg=[-13.09386, 10.1153, -9.01478], frames=4)
    right.lower(meters=0.10663, drift_xy=[-0.00143, -0.03166], turn_deg=[-15.98906, 35.88023, 4.86292], frames=6)
    right.translate([-0.01233, 0.00595, -0.00851], turn_deg=[-2.39461, 4.65812, 5.21831], frames=5)

    run_together({'left': left, 'right': right}, frame_count=221, step=advance_frame)

perform()
