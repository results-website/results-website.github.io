# Grasp the yellow duck
duck_pose = sample_grasp_pose("duck")
goto_pose(duck_pose[0], duck_pose[1])
close_gripper()

# Move to the dustpan and place the duck inside
dustpan_pose = sample_grasp_pose("dustpan")
goto_pose(dustpan_pose[0], dustpan_pose[1])
open_gripper()
