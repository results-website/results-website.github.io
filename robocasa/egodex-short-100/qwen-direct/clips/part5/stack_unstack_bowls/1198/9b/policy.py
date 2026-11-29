# Define the order of stacking based on the video
stacking_order = ["light blue", "orange", "dark blue", "light green", "purple"]

# Function to stack bowls
def stack_bowls():
    for i in range(len(stacking_order)):
        # Get the current bowl's pose
        current_bowl = stacking_order[i]
        pose = get_object_pose(current_bowl, return_bbox_extent=False)
        
        # Move to the current bowl's position
        goto_pose(pose[0], pose[1], z_approach=0.06)
        
        # Close the gripper to grasp the bowl
        close_gripper()
        
        # Move to the next bowl's position (if not the last one)
        if i < len(stacking_order) - 1:
            next_bowl = stacking_order[i + 1]
            next_pose = get_object_pose(next_bowl, return_bbox_extent=False)
            goto_pose(next_pose[0], next_pose[1], z_approach=0.06)
            
            # Open the gripper to place the bowl
            open_gripper()
            
            # Move back to the current bowl's position
            goto_pose(pose[0], pose[1], z_approach=0.06)
            
            # Close the gripper to grasp the current bowl again
            close_gripper()
        
        # Move to the stack position (above the last placed bowl)
        stack_pose = get_object_pose(current_bowl, return_bbox_extent=False)
        stack_pose = stack_pose[0] + np.array([0, 0, 0.06])
        goto_pose(stack_pose, pose[1], z_approach=0.06)
        
        # Open the gripper to release the bowl
        open_gripper()

# Execute the stacking process
stack_bowls()
