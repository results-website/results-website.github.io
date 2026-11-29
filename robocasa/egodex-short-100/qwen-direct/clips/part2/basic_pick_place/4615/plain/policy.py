# Grasp the donut on the baking tray
donut_pose = sample_grasp_pose("donut")
goto_pose(donut_pose[0], donut_pose[1], z_approach=0.05)
close_gripper()

# Lift the donut and move towards the bowl
bowl_pose = get_object_pose("bowl")[0]
goto_pose(bowl_pose, bowl_pose, z_approach=0.1)

# Place the donut into the bowl
goto_pose(bowl_pose, bowl_pose, z_approach=0.0)
open_gripper()
