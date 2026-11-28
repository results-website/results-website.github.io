from motion_plan import ArmPlan, run_together

def perform():

    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0, relative_to=None)
    left.begin(0, [0.44334, 0.05332, 0.24463], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.close_at(frame=2)
    left.translate([0.00498, 0.00173, -0.00268], turn_deg=[0.88688, -0.17928, 8.95387], frames=5)
    left.translate([-0.06955, -0.01878, -0.00361], turn_deg=[4.22831, 2.46041, -20.6456], frames=8)
    # Measured outward and return strokes in order.
    for offset_m, turn_deg, duration in [
        ([0.06695, 0.02337, -0.00403], [0.20004, -5.19632, 17.5084], 7),
        ([-0.06611, -0.02488, 0.00114], [0.70246, 0.23069, -19.23862], 7),
        ([0.05964, 0.02047, 0.00022], [-0.79606, -1.79493, 18.57447], 8),
        ([-0.05315, -0.01908, 0.00566], [-1.72978, 5.54222, -17.99516], 6),
        ([0.06249, 0.02109, 0.00257], [-1.6744, -2.64212, 23.02135], 8),
        ([-0.04275, -0.01438, 0.00227], [-0.4771, 2.95606, -18.96851], 6),
        ([0.03781, 0.01048, 0.00111], [-1.19753, -0.28931, 18.91967], 8),
        ([-0.03419, -0.01007, -0.00666], [2.60569, -0.93575, -16.11261], 7),
        ([0.03962, 0.01461, 0.00085], [-0.91553, -0.99817, 12.08798], 7),
        ([-0.04723, -0.01562, 0.00199], [-0.48491, 1.00897, -18.15567], 6),
        ([0.06738, 0.02715, -0.00126], [1.29361, -0.42438, 21.49412], 8),
        ([-0.05702, -0.0247, 0.00453], [0.53866, 0.77761, -16.39702], 7),
    ]:
        left.stroke(offset_m, turn_deg=turn_deg, frames=duration)
    for _ in range(2):
        left.stroke([0.05502, 0.02774, -0.00024], turn_deg=[-0.54605, 0.57819, -0.73014], frames=7.5)
        left.stroke([-0.06106, -0.03008, 0.00178], turn_deg=[-0.54605, 0.57819, -0.73014], frames=7.5)
    left.translate([0.04857, 0.02269, -0.0034], turn_deg=[1.54315, 0.20449, 13.76282], frames=7)
    left.translate([-0.07113, -0.03283, 0.00129], turn_deg=[-1.65046, -4.59646, -18.41442], frames=7)
    left.translate([0.04035, 0.01885, -0.00167], turn_deg=[-0.70827, 3.11183, 5.46967], frames=6)
    left.translate([-0.02054, -0.01531, -0.00038], turn_deg=[0.31198, -1.67603, -1.30129], frames=8)
    left.translate([0.06145, 0.02973, 0.00103], turn_deg=[-2.01497, 3.93084, 9.40709], frames=9)
    left.hold(frames=20)
    left.lift(meters=0.07886, drift_xy=[-0.03027, 0.00752], turn_deg=[-33.78128, -28.68712, -5.72634], frames=23)
    left.hold(frames=25)
    left.lower(meters=0.06351, drift_xy=[-0.02931, -0.02235], turn_deg=[31.00213, 18.61563, -14.34948], frames=15)
    left.translate([0.04053, 0.00764, -0.00753], turn_deg=[3.60732, 0.9936, 17.50128], frames=7)
    left.translate([-0.02223, -0.00349, -0.00011], turn_deg=[1.22797, 1.29026, -10.49386], frames=7)
    left.translate([0.03459, 0.01087, 0.00275], turn_deg=[-1.11591, 2.8091, 13.67951], frames=6)
    left.translate([-0.03621, -0.01509, -0.00088], turn_deg=[1.41528, -3.33804, -10.17393], frames=6)
    left.translate([0.04882, 0.0246, 2e-05], turn_deg=[-0.60459, 6.12288, 13.50429], frames=7)
    left.translate([-0.04027, -0.02114, -0.00021], turn_deg=[0.23164, -5.4779, -11.12842], frames=7)
    left.translate([0.05352, 0.02911, -0.00245], turn_deg=[2.28502, 2.33664, 16.8845], frames=7)
    left.translate([-0.01987, -0.01236, -0.003], turn_deg=[1.4466, -3.32356, -7.03034], frames=4)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1, relative_to=None)
    right.begin(0, [0.50631, -0.07203, 0.34987], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=175)
    right.hold(frames=191)
    right.translate([-0.01177, 0.04012, -0.03439], turn_deg=[-36.62731, -9.71787, -2.34841], frames=27)
    right.lift(meters=0.04277, drift_xy=[-0.01389, -0.0152], turn_deg=[24.30583, -1.28032, 7.53215], frames=32)
    right.translate([0.02187, -0.02617, -0.0012], turn_deg=[13.19381, 10.46232, -3.90278], frames=10)
    right.hold(frames=39)

    run_together({'left': left, 'right': right}, frame_count=300, step=advance_frame)

perform()
