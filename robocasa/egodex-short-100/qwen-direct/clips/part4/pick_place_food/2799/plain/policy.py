# Grasp the grapes on the plate
grapes_pose = sample_grasp_pose("grapes")
goto_pose(grapes_pose[0], grapes_pose[1], z_approach=0.05)
close_gripper()

# Lift the grapes from the plate
goto_pose(grapes_pose[0] + np.array([0, 0, 0.1]), grapes_pose[1], z_approach=0.0)
open_gripper()

# Move to the basket
basket_pose = get_object_pose("basket")[0]
goto_pose(basket_pose, basket_pose[1], z_approach=0.1)

# Place the grapes into the basket
close_gripper()
open_gripper()
