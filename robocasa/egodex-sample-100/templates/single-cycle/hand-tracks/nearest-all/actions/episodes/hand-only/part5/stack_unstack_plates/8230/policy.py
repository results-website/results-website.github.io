from timed_hand import TimedHand, run_hands


def phase_1_carry_red_plate(right):
    # 0–0.6 s · Hand picks up the red plate and moves it to the left.
    right.begin(frame=0, position=[0.33035, -0.07563, 0.25593], xyzw=[1.0, 0.0, 0.0, 0.0])
    right.open_at(frame=6)
    right.translate([0.00654, 0.13231, -0.03815], turn_deg=[-32.37497, 9.81254, 5.0129], frames=12)
    right.lift(meters=0.02196, drift_xy=[0.00564, 0.02026], turn_deg=[6.14319, -13.71417, 4.6664], frames=5)

def phase_2_carry_yellow_plate(right):
    # 0.6–1.2 s · Hand picks up the yellow plate and moves it to the left.
    right.begin(frame=18, position=[0.35128, 0.07575, 0.26944], xyzw=[0.98103, 0.04684, 0.05673, 0.17936])
    right.approach_grasp(start=18, at=22, locate=lambda: sample_grasp_pose('yellow plate'))
    right.close_at(frame=22)
    right.translate([0.08701, -0.0503, 0.0628], turn_deg=[22.27089, -1.22473, -14.74366], frames=7)
    right.lower(meters=0.06407, drift_xy=[0.04946, -0.02129], turn_deg=[-15.39308, 15.8456, -8.43001], frames=5)
    right.translate([-0.03951, 0.00013, -0.01587], turn_deg=[-2.43752, 17.67458, -2.42092], frames=5)

def phase_3_carry_green_plate(right):
    # 1.2–1.8 s · Hand picks up the green plate and moves it to the left.
    right.begin(frame=36, position=[0.41132, 0.00331, 0.25164], xyzw=[0.93462, -0.15589, -0.25426, 0.19374])
    right.open_at(frame=36)
    right.approach_grasp(start=37, at=40, locate=lambda: sample_grasp_pose('green plate'))
    right.close_at(frame=40)
    right.translate([-0.06109, 0.00377, -0.02445], turn_deg=[-8.72924, 9.37485, 0.14219], frames=6)
    right.lift(meters=0.07901, drift_xy=[0.00558, 0.02892], turn_deg=[7.21507, -30.42936, 6.6908], frames=5)
    right.translate([0.02321, 0.00626, 0.01693], turn_deg=[6.06843, -6.84106, 2.9935], frames=2)
    right.translate([0.08782, -0.01681, -0.02716], turn_deg=[-2.21366, -1.14706, -4.77336], frames=4)

def phase_4_carry_blue_plate(right):
    # 1.8–2.4 s · Hand picks up the blue plate and moves it to the left.
    right.begin(frame=54, position=[0.4925, 0.01746, 0.27535], xyzw=[0.97143, -0.18423, -0.02047, 0.1482])
    right.open_at(frame=58)
    right.lower(meters=0.03998, drift_xy=[0.01555, -0.02379], turn_deg=[12.57325, 27.50222, -4.25439], frames=5)
    right.translate([-0.01109, -0.10688, -0.00812], turn_deg=[-13.05576, 13.71314, -30.79685], frames=6)
    right.turn(rotvec_deg=[-9.89707, -7.89573, 0.38167], drift_m=[0.00466, -0.00425, 0.00863], frames=6)

def phase_5_stack_stack_of_plates(right):
    # 2.4–3.3 s · Hand stacks all the plates on top of each other.
    right.begin(frame=72, position=[0.5107, -0.10989, 0.2459], xyzw=[-0.83143, 0.46932, 0.24898, -0.1627])
    right.translate([0.01796, 0.07623, -0.00078], turn_deg=[1.82459, -14.82715, 24.15918], frames=10)
    right.lower(meters=0.0148, drift_xy=[-0.00702, -0.01132], turn_deg=[5.11602, 0.06348, 1.77804], frames=6)
    right.close_at(frame=90)
    right.lift(meters=0.04923, drift_xy=[-0.00816, -0.04614], turn_deg=[49.13426, -17.66027, -4.61838], frames=6)
    right.translate([-0.00207, -0.01039, 0.00475], turn_deg=[6.13519, -1.7705, -0.06071], frames=4)


def perform():
    right = TimedHand(goto_pose, open_gripper, close_gripper)
    phase_1_carry_red_plate(right)
    phase_2_carry_yellow_plate(right)
    phase_3_carry_green_plate(right)
    phase_4_carry_blue_plate(right)
    phase_5_stack_stack_of_plates(right)
    run_hands({'right': right}, frame_count=101, step=advance_frame)


perform()
