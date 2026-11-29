# Grasp the yellow die
die_pose = sample_grasp_pose("die")
goto_pose(die_pose[0], die_pose[1])
close_gripper()

# Move to the tub and place the die inside
tub_pose = sample_grasp_pose("tub")
goto_pose(tub_pose[0], tub_pose[1])
open_gripper()
