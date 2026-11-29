import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects
ice_cubes = "ice_cubes"
cup = "cup"
tray = "tray"

# Function to get the pose of an object
def get_pose(object_name):
    return get_object_pose(object_name, return_bbox_extent=False)

# Function to move the robot to a specific pose
def move_to_pose(position, quaternion):
    goto_pose(position, quaternion, z_approach=0.06)

# Function to open and close the gripper
def gripper_action(action):
    if action == "open":
        open_gripper()
    elif action == "close":
        close_gripper()

# Step 1: Move to the tray and grasp an ice cube
pose_tray = get_pose(tray)
move_to_pose(pose_tray[0], pose_tray[1])
gripper_action("open")
move_to_pose(pose_tray[0] + np.array([0.05, 0.0, 0.0]), pose_tray[1])
gripper_action("close")

# Step 2: Move to the cup and release the ice cube
pose_cup = get_pose(cup)
move_to_pose(pose_cup[0], pose_cup[1])
gripper_action("open")

# Step 3: Repeat for three ice cubes
for _ in range(3):
    # Move back to the tray to get another ice cube
    move_to_pose(pose_tray[0], pose_tray[1])
    gripper_action("close")
    
    # Move to the cup and release the ice cube
    move_to_pose(pose_cup[0], pose_cup[1])
    gripper_action("open")
