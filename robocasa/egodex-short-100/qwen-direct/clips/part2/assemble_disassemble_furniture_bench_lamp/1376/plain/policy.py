# Grasp the bulb
sample_grasp_pose('bulb')
# Remove the bulb from the lamp base
goto_pose(bulb_position, bulb_quaternion, z_approach=0.1)
close_gripper()
# Lift the bulb
goto_pose(bulb_position + np.array([0, 0, 0.1]), bulb_quaternion, z_approach=0.0)
open_gripper()
