# Grasp the first die
sample_grasp_pose("die_1")
# Grasp the second die
sample_grasp_pose("die_2")
# Roll the first die
goto_pose(die_1_pose[0], die_1_pose[1], z_approach=0.1)
close_gripper()
open_gripper()
# Roll the second die
goto_pose(die_2_pose[0], die_2_pose[1], z_approach=0.1)
close_gripper()
open_gripper()
