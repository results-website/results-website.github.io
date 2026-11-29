```python
# Grasp the bottle to stabilize it
sample_grasp_pose("bottle")

# Grasp the cap
sample_grasp_pose("cap")

# Unscrew the cap by rotating it counter-clockwise
# (Simulated by moving the cap in a circular motion around the bottle neck)
goto_pose(cap_position, cap_quaternion, z_approach=0.1)
# Rotate the cap counter-clockwise
# (This is a simplified representation; actual unscrewing requires multiple small rotations)
# In practice, this would involve a loop with small angular increments
# For now, we simulate the action with a single move to a new position
goto_pose(cap_position + np.array([0.0, 0.0, 0.05]), cap_quaternion, z_approach=0.0)

# Release the cap on the table
close_gripper()
```

Note: The actual unscrewing motion requires multiple small rotations, which is not directly supported by the available Franka CaP-X calls. The above code simulates the action with a single move to a new position, which is a simplification. In a real implementation, you would need to use a loop with small angular increments to simulate the unscrewing motion.
