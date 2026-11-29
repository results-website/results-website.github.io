# The video shows a person picking up a small object (likely the plush object) from a table and placing it into a transparent container. The task is to replicate this action.

# Step 1: Grasp the plush object
p, q = sample_grasp_pose("plush_object")
open_gripper()
goto_pose(p, q, z_approach=0.06)
close_gripper()

# Step 2: Move to the container and place the object inside
container_pose = sample_grasp_pose("container")
goto_pose(container_pose[0], container_pose[1], z_approach=0.06)
open_gripper()  # Release the object into the container
close_gripper()  # Close gripper to secure the object in the container
