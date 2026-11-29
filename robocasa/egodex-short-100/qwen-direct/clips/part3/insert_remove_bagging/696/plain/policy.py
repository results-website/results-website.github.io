# Grasp the Target bag
sample_grasp_pose("Target bag")

# Open the bag
open_gripper()

# Grasp the plastic object inside the bag
sample_grasp_pose("plastic object")

# Remove the plastic object from the bag
close_gripper()

# Place the plastic object on the table
goto_pose("plastic object", "table")

# Grasp the bunny object inside the bag
sample_grasp_pose("bunny object")

# Remove the bunny object from the bag
close_gripper()

# Place the bunny object on the table
goto_pose("bunny object", "table")
