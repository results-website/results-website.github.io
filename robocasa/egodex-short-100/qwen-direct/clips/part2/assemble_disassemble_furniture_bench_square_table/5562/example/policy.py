# Assemble the square table by placing the white blocks into their respective slots
p1, q1 = sample_grasp_pose("block1")  # Sample grasp pose for the first block
goto_pose(p1, q1, z_approach=0.06)
close_gripper()  # Grasp the first block

p2, q2 = sample_grasp_pose("block2")  # Sample grasp pose for the second block
goto_pose(p2, q2, z_approach=0.06)
close_gripper()  # Grasp the second block

# Place the blocks into their respective slots
slot1_pos, slot1_quat, _ = get_object_pose("slot1", return_bbox_extent=True)
goto_pose(slot1_pos, slot1_quat, z_approach=0.06)
open_gripper()  # Release the first block into the slot

slot2_pos, slot2_quat, _ = get_object_pose("slot2", return_bbox_extent=True)
goto_pose(slot2_pos, slot2_quat, z_approach=0.06)
open_gripper()  # Release the second block into the slot
