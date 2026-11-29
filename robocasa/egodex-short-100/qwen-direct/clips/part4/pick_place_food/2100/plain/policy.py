# Grasp the burger on the plate
sample_grasp_pose('burger')
# Pick up the burger
close_gripper()
# Move to the basket
goto_pose(basket_pose, basket_quat)
# Place the burger into the basket
open_gripper()
