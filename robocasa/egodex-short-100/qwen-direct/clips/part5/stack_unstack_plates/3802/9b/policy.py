import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the order of plates to stack: blue, yellow, green, red
plate_order = ["blue", "yellow", "green", "red"]

for i, plate_name in enumerate(plate_order):
    # Sample a grasp pose for the current plate
    p, q = sample_grasp_pose(plate_name)
    
    # Move to the grasp pose
    goto_pose(p, q, z_approach=0.06)
    
    # Close the gripper to grasp the plate
    close_gripper()
    
    # Move to the position above the stack (if not the first plate)
    if i > 0:
        # Get the pose of the topmost plate in the stack
        top_plate_name = plate_order[i-1]
        p_top, q_top = sample_grasp_pose(top_plate_name)
        landmark, _, _ = get_object_pose(top_plate_name, return_bbox_extent=True)
        p_stack = landmark + np.array([0, 0, 0.06])
        q_stack = q_top
        
        goto_pose(p_stack, q_stack, z_approach=0.06)
    
    # Move to the final position to place the plate
    p_final, q_final = sample_grasp_pose(plate_name)
    goto_pose(p_final, q_final, z_approach=0.06)
    
    # Open the gripper to release the plate
    open_gripper()
