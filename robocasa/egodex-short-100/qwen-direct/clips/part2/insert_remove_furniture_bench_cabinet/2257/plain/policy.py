# Grasp the first die
sample_grasp_pose("die_1")
# Move to the cabinet location
goto_pose(cabinet_pose, cabinet_quat)
# Insert the die into the cabinet
close_gripper()
# Repeat for the remaining dice
for die in ["die_2", "die_3", "die_4"]:
    sample_grasp_pose(die)
    goto_pose(cabinet_pose, cabinet_quat)
    close_gripper()
