from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.06775, 0.08274, 0.0204], [10.88914, 2.84559, -2.28152], 49)
    right.lower(0.03013, [0.03075, -0.01514], [0.04219, 21.22276, 2.74024], 49)
    right.translate([-0.10664, 0.04914, -0.0216], [-19.26976, 0.74777, 8.9748], 49)
    right.stroke([0.04031, 0.10138, -0.00161], [0.15692, -3.02687, 18.90156], 31)
    right.stroke([-0.08006, -0.13414, -0.01604], [-16.44367, -12.78847, -7.94725], 18)

    run_together({'right': right}, 197, step=advance_frame)

def variant_2(start):
    """Pool CD using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.07748, 0.06533, 0.02382], [25.6771, 16.60541, 7.41018], 53)
    right.translate([0.00217, 0.01205, -0.00103], [5.17532, -5.2679, -11.89844], 53)
    right.lift(0.11234, [-0.00146, 0.09126], [-16.65824, -7.60207, 23.9226], 53)
    right.stroke([-0.04543, 0.06506, -0.0905], [-18.03953, 8.02461, 16.79404], 40)
    right.stroke([-0.0336, -0.11681, 0.03611], [9.65517, -27.25932, -8.93155], 13)
    right.close_at(0)

    run_together({'right': right}, 213, step=advance_frame)
