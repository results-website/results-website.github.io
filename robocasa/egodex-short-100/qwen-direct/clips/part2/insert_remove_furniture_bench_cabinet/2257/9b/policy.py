import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the landmark for the cabinet
cabinet_landmark = np.array([0.5, 0.5, 0.5])  # Example position, adjust as needed

# Loop through each die to insert into the cabinet
for _ in range(5):  # Assuming there are 5 dice
    # Sample a grasp pose for a die
    die_pose = sample_grasp_pose("die")
    
    # Move to the grasp pose
    goto_pose(die_pose[0], die_pose[1], z_approach=0.06)
    
    # Close the gripper to grasp the die
    close_gripper()
    
    # Move to the cabinet landmark
    goto_pose(cabinet_landmark, np.array([0, 0, 1]), z_approach=0.06)
    
    # Open the gripper to release the die
    open_gripper()
    
    # Move back to the initial position
    goto_pose(die_pose[0], die_pose[1], z_approach=0.06)
