# Assemble chair by attaching leg to seat
p, q = sample_grasp_pose("leg piece")
goto_pose(p, q, z_approach=0.06)
close_gripper()
p, q = sample_grasp_pose("seat piece")
goto_pose(p, q, z_approach=0.06)
close_gripper()
# Attach leg to seat
p, q = sample_grasp_pose("seat piece")
goto_pose(p, q, z_approach=0.06)
open_gripper()
p, q = sample_grasp_pose("leg piece")
goto_pose(p, q, z_approach=0.06)
close_gripper()
