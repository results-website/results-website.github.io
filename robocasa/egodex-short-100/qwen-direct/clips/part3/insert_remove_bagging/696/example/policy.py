# Remove a plastic object and a bunny object from a bag on a pink tablecloth with a lavender background.

# Grasp the Target bag
p, q = sample_grasp_pose("Target bag")
goto_pose(p, q, z_approach=0.06)
close_gripper()

# Remove the plastic object from the bag
p, q = sample_grasp_pose("plastic object")
goto_pose(p, q, z_approach=0.06)
close_gripper()
open_gripper()

# Remove the bunny object from the bag
p, q = sample_grasp_pose("bunny object")
goto_pose(p, q, z_approach=0.06)
close_gripper()
open_gripper()
