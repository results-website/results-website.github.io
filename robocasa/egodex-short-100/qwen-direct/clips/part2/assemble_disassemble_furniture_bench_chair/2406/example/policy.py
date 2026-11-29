# Assemble a chair from white plastic parts on a blue tablecloth
# The robot will pick up and attach the small white cube to the main chair frame

p, q = sample_grasp_pose("small white cube")  # Sample grasp pose for the small cube
goto_pose(p, q, z_approach=0.06)  # Move to the cube with a slight approach
close_gripper()  # Grasp the small cube
p, q = sample_grasp_pose("chair frame")  # Sample grasp pose for the chair frame
goto_pose(p, q, z_approach=0.06)  # Move to the chair frame
open_gripper()  # Release the cube onto the chair frame
close_gripper()  # Re-grasp to secure the cube in place
