# Grasp the first die
sample_grasp_pose("die_1")
# Move to the die's position
goto_pose(die_1_position, die_1_quaternion)
# Close the gripper to pick up the die
close_gripper()
# Move to a new position to place the die
goto_pose(new_position, new_quaternion)
# Open the gripper to release the die
open_gripper()
# Repeat for the remaining dice
for die in ["die_2", "die_3", "die_4"]:
    sample_grasp_pose(die)
    goto_pose(die_position, die_quaternion)
    close_gripper()
    goto_pose(new_position, new_quaternion)
    open_gripper()
