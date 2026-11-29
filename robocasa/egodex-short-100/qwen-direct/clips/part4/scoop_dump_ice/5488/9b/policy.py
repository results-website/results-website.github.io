import numpy as np
from scipy.spatial.transform import Rotation as R

# Define object names
ice_tray = "ice_tray"
scooper = "scooper"
cup = "cup"

# Function to get the pose of an object
def get_pose(object_name):
    return get_object_pose(object_name, return_bbox_extent=False)

# Function to move the robot arm to a specific pose
def move_to_pose(position, quaternion):
    goto_pose(position, quaternion, z_approach=0.06)

# Function to open and close the gripper
def manipulate_gripper(action):
    if action == "open":
        open_gripper()
    elif action == "close":
        close_gripper()

# Step 1: Move to the ice tray and scoop ice cubes
pose_tray = get_pose(ice_tray)
move_to_pose(pose_tray[0], pose_tray[1])
manipulate_gripper("open")
move_to_pose(pose_tray[0] + np.array([0.0, 0.0, 0.05]), pose_tray[1])
manipulate_gripper("close")

# Step 2: Move to the cup and pour the ice cubes
pose_cup = get_pose(cup)
move_to_pose(pose_cup[0], pose_cup[1])
manipulate_gripper("open")
move_to_pose(pose_cup[0] + np.array([0.0, 0.0, 0.05]), pose_cup[1])
manipulate_gripper("close")

# Step 3: Return the scooper to its original position
pose_scooper = get_pose(scooper)
move_to_pose(pose_scooper[0], pose_scooper[1])
manipulate_gripper("open")
move_to_pose(pose_scooper[0] + np.array([0.0, 0.0, 0.05]), pose_scooper[1])
manipulate_gripper("close")
