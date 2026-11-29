from timed_hand import TimedHand, run_hands


def phase_1_other_coffee_lid(left, right):
    # 0–0.9 s · hands hover over objects on table
    left.begin(frame=0, position=[0.47925, 0.12292, 0.25801], xyzw=[1.0, 0.0, 0.0, 0.0])
    left.hold(frames=26)
    right.begin(frame=0, position=[0.48003, -0.09767, 0.26749], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=4)
    right.turn(rotvec_deg=[11.59556, 2.55765, 3.34809], drift_m=[-0.00224, 0.00165, 0.0029], frames=20)
    right.translate([-0.00139, 0.03755, -0.0047], turn_deg=[-55.98862, -6.07886, 14.57447], frames=6)

def phase_2_carry_coffee_lid(right):
    # 0.9–1.9 s · right hand picks up coffee lid
    right.begin(frame=27, position=[0.47831, -0.04323, 0.27032], xyzw=[-0.87618, -0.16868, 0.01731, -0.45118])
    right.translate([0.00857, 0.05141, -0.02567], turn_deg=[-30.95002, 12.26567, 14.10781], frames=8)
    right.lower(meters=0.02544, drift_xy=[0.00235, 0.00605], turn_deg=[-1.28685, 4.29202, -0.91768], frames=15)
    right.lift(meters=0.11088, drift_xy=[0.00117, 0.01888], turn_deg=[11.65071, -6.29748, 6.68371], frames=6)

def phase_3_carry_coffee_lid(right):
    # 1.9–2.7 s · right hand carries coffee lid to container
    right.begin(frame=57, position=[0.50289, 0.03621, 0.37731], xyzw=[-0.74348, -0.34039, 0.01444, -0.57546])
    right.translate([0.06254, -0.0117, 0.03659], turn_deg=[-2.58946, -5.93471, -11.07905], frames=4)
    right.translate([0.04511, -0.0108, -0.01613], turn_deg=[-5.63818, -0.86865, -5.72029], frames=4)
    right.approach_grasp(start=57, at=68, locate=lambda: sample_grasp_pose('coffee lid'))
    right.close_at(frame=68)
    right.lower(meters=0.02603, drift_xy=[0.01252, -0.02073], turn_deg=[-4.70603, 4.04467, -10.41828], frames=15)

def phase_4_other_coffee_lid(right):
    # 2.7–3.5 s · right hand puts coffee lid inside container
    right.begin(frame=81, position=[0.62227, -0.01151, 0.37177], xyzw=[-0.7252, -0.14286, 0.16593, -0.6528])
    right.translate([-0.01767, -0.01044, -0.00165], turn_deg=[4.59199, -1.74893, 2.42458], frames=5)
    right.open_at(frame=88)
    right.translate([-0.13417, 0.01347, -0.00438], turn_deg=[68.71753, -6.36851, 20.42527], frames=7)
    right.lower(meters=0.06066, drift_xy=[-0.03165, -0.02726], turn_deg=[16.84651, 8.09908, -4.5262], frames=6)
    right.lower(meters=0.01394, drift_xy=[-0.00119, -0.00393], turn_deg=[4.48118, 2.15148, -2.93322], frames=6)


def perform():
    left = TimedHand(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    right = TimedHand(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    phase_1_other_coffee_lid(left, right)
    phase_2_carry_coffee_lid(right)
    phase_3_carry_coffee_lid(right)
    phase_4_other_coffee_lid(right)
    run_hands({'left': left, 'right': right}, frame_count=106, step=advance_frame)


perform()
