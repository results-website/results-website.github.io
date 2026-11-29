# Assemble a chair by attaching the seat to the legs
p_seat, q_seat = sample_grasp_pose("seat")
p_legs, q_legs = sample_grasp_pose("legs")
goto_pose(p_seat, q_seat, z_approach=0.06)
close_gripper()
goto_pose(p_legs, q_legs, z_approach=0.06)
close_gripper()
