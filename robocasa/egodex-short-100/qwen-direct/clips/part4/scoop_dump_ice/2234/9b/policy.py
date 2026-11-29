import numpy as np
from scipy.spatial.transform import Rotation as R

# Define the objects
ice_cubes = ["ice_cube_1", "ice_cube_2", "ice_cube_3"]
cup = "cup"
tray = "tray"

# Function to get the pose of an object
def get_pose(object_name):
    return get_object_pose(object_name, return_bbox_extent=False)

# Function to move the robot to a specific pose
def move_to_pose(position, quaternion):
    goto_pose(position, quaternion, z_approach=0.06)

# Function to grasp an object
def grasp_object(object_name):
    p, q = sample_grasp_pose(object_name)
    move_to_pose(p, q)
    close_gripper()

# Function to release an object
def release_object():
    open_gripper()

# Function to place an object in a specific location
def place_object(object_name, target_position, target_quaternion):
    move_to_pose(target_position, target_quaternion)
    release_object()

# Main task execution
for i in range(3):
    # Grasp the ice cube
    grasp_object(ice_cubes[i])
    
    # Move the ice cube to the cup
    cup_pose = get_pose(cup)
    ice_cube_pose = get_pose(ice_cubes[i])
    target_position = cup_pose[0] + np.array([0, 0, 0.05])  # Move slightly above the cup
    target_quaternion = cup_pose[1]
    
    place_object(ice_cubes[i], target_position, target_quaternion)
    
    # Release the ice cube
    release_object()
