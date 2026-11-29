# Assemble chair from furniture bench components
# The robot is shown placing a small white block onto a central structure

p, q = sample_grasp_pose("small white block")
open_gripper()
goto_pose(p, q, z_approach=0.06)
close_gripper()  # grasp the small white block

# Move to the central structure and place the block
p, q = sample_grasp_pose("central structure")
goto_pose(p, q, z_approach=0.06)
open_gripper()  # release the block onto the central structure
