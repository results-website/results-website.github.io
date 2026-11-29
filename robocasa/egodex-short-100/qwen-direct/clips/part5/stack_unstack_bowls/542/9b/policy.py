# Define the order of stacking: orange, blue, light blue, purple
stack_order = ["orange", "blue", "light blue", "purple"]

# Initial setup: assume all bowls are on the table and not stacked
for bowl in stack_order:
    # Sample grasp pose for the current bowl
    p, q = sample_grasp_pose(bowl)
    
    # Move to the grasp pose
    goto_pose(p, q, z_approach=0.06)
    
    # Close the gripper to grasp the bowl
    close_gripper()
    
    # Get the pose of the bowl that is already on the stack (if any)
    if stack_order.index(bowl) > 0:
        previous_bowl = stack_order[stack_order.index(bowl) - 1]
        p_prev, q_prev = sample_grasp_pose(previous_bowl)
        landmark, _, _ = get_object_pose(previous_bowl, return_bbox_extent=True)
        p_target = landmark + np.array([0, 0, 0.06])  # Move above the previous bowl
        q_target = q_prev  # Use the same orientation as the previous bowl
    else:
        # For the first bowl, just move to a fixed position above the table
        p_target = np.array([0, 0, 0.06])
        q_target = np.array([0, 0, 0, 1])  # Identity quaternion
    
    # Move to the target position above the previous bowl or the table
    goto_pose(p_target, q_target, z_approach=0.06)
    
    # Open the gripper to place the bowl
    open_gripper()
    
    # Move back to the initial grasp pose to pick up the next bowl
    goto_pose(p, q, z_approach=0.06)
