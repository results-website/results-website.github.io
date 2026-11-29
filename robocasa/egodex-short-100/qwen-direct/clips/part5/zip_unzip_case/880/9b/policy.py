# Pick up the white object and place it inside the black case
p, q = sample_grasp_pose("white object")
open_gripper()
goto_pose(p, q, z_approach=0.06)
close_gripper()
goto_pose(get_object_pose("black case")[0], get_object_pose("black case")[1], z_approach=0.06)
open_gripper()
goto_pose(get_object_pose("white object")[0], get_object_pose("white object")[1], z_approach=0.06)
close_gripper()

# Zip up the black case using the left hand
p, q = sample_grasp_pose("black case")
open_gripper()
goto_pose(p, q, z_approach=0.06)
close_gripper()
goto_pose(get_object_pose("black case")[0], get_object_pose("black case")[1], z_approach=0.06)
open_gripper()
goto_pose(get_object_pose("black case")[0], get_object_pose("black case")[1], z_approach=0.06)
close_gripper()
