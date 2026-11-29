# Grasp the main chair piece
goto_pose(chair_main_pose, chair_main_quat)
sample_grasp_pose('chair_main')

# Grasp the first small piece
goto_pose(piece1_pose, piece1_quat)
sample_grasp_pose('piece1')

# Attach piece1 to chair_main
close_gripper()
# (Assume attachment is done by aligning and pressing together)
open_gripper()

# Grasp the second small piece
goto_pose(piece2_pose, piece2_quat)
sample_grasp_pose('piece2')

# Attach piece2 to chair_main
close_gripper()
# (Assume attachment is done by aligning and pressing together)
open_gripper()

# Grasp the third small piece
goto_pose(piece3_pose, piece3_quat)
sample_grasp_pose('piece3')

# Attach piece3 to chair_main
close_gripper()
# (Assume attachment is done by aligning and pressing together)
open_gripper()
