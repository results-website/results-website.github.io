from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.lift(0.13617, [0.06532, 0.087], [-16.95433, 19.75891, 19.56649], 97)
    right.stroke([0.0415, -0.03194, -0.07706], [-31.2888, 15.8246, -25.44138], 48)
    right.stroke([-0.04554, 0.10126, 0.03877], [3.82439, -7.85297, 42.80569], 49)
    right.stroke([-0.08136, 0.03163, -0.04315], [-18.5976, -16.4571, 10.05029], 12)
    right.stroke([0.12709, -0.00813, 0.02514], [32.36189, 28.53941, -23.61954], 84)
    right.translate([-0.10972, -0.11492, -0.01755], [7.42958, -20.12425, 0.41843], 97)
    right.open_at(79)
    right.close_at(222)
    right.open_at(259)

    run_together({'right': right}, 388, step=advance_frame)

def variant_2(start):
    """Pool CD using 4 phases."""


    right = ArmPlan(goto_pose, open_gripper, close_gripper)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.translate([0.03815, 0.1441, 0.05048], [-30.37706, 14.86379, 1.38017], 108)
    right.stroke([0.01582, 0.04611, 0.01303], [35.48237, 21.53841, -7.57153], 54)
    right.stroke([0.00788, -0.13444, -0.00205], [-30.14287, 1.63397, -10.36323], 54)
    right.stroke([-0.06486, 0.12622, 0.0461], [20.41882, -0.86522, 41.09138], 82)
    right.stroke([0.02786, -0.03728, -0.00896], [-4.31703, -7.97491, 8.06315], 27)
    right.translate([-0.01158, -0.09991, -0.06127], [20.12753, -8.98945, -28.48144], 108)
    right.close_at(270)
    right.open_at(302)

    run_together({'right': right}, 434, step=advance_frame)
