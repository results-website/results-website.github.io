from motion_plan import ArmPlan, run_together

# Inject the CaP-X runtime API into this module before dispatch.
# Each start is a mapping from hand name to registered wrist XYZ, in meters.

def variant_1(start):
    """Pool AB using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.translate([0.0796, -0.02717, 0.03582], [3.00111, 3.57811, 23.97041], 34)
    left.translate([-0.06487, 0.02086, 0.04846], [-12.18611, 4.38174, -14.26154], 35)
    left.turn([3.04836, -36.90645, 5.17866], [-0.00171, -0.03994, -0.01106], 35)
    left.translate([0.03747, 0.07478, -0.02268], [-4.97653, 34.85952, 4.64081], 34)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.stroke([0.07257, 0.04164, -0.005], [-26.50055, 4.39122, -15.2055], 17)
    right.stroke([-0.03002, 0.00052, 0.03392], [6.5886, -12.83624, 3.40909], 17)
    right.turn([0.47755, 26.17066, -12.61313], [0.02398, 0.00883, -0.00649], 35)
    right.lift(0.04178, [-0.04528, -0.00548], [7.72046, -3.12954, 21.36334], 35)
    right.turn([-10.81683, -26.17796, 4.22506], [0.01313, 0.00066, -0.03293], 34)
    right.open_at(2)

    run_together({'left': left, 'right': right}, 139, step=advance_frame)

def variant_2(start):
    """Pool CD using 4 phases."""


    left = ArmPlan(goto_pose_arm0, open_gripper_arm0, close_gripper_arm0)
    left.begin(0, start['left'], [1, 0, 0, 0])
    left.lift(0.07565, [0.01927, -0.02126], [-7.60597, 11.71554, -13.19575], 33)
    left.turn([23.36631, -11.19881, -4.41313], [-0.01291, 0.00722, 0.01435], 33)
    left.lower(0.05723, [0.00255, -0.00855], [-6.67596, -16.47262, 14.80482], 34)
    left.translate([-0.01032, 0.02489, -0.01857], [-17.1019, 2.3176, -9.84543], 33)

    right = ArmPlan(goto_pose_arm1, open_gripper_arm1, close_gripper_arm1)
    right.begin(0, start['right'], [1, 0, 0, 0])
    right.lift(0.05028, [0.02396, 0.02534], [-0.46483, -20.47861, -1.5636], 33)
    right.translate([0.00746, 0.01039, -0.00389], [-5.73285, -3.07085, -4.44903], 33)
    right.stroke([0.03168, 0.03228, -0.04091], [-31.74478, 18.13163, -13.50777], 26)
    right.stroke([-0.01924, -0.02186, 0.02673], [12.19782, 26.43499, 14.84679], 8)
    right.translate([-0.04698, -0.06778, -0.01049], [14.72772, -11.44719, -18.26184], 33)

    run_together({'left': left, 'right': right}, 134, step=advance_frame)
