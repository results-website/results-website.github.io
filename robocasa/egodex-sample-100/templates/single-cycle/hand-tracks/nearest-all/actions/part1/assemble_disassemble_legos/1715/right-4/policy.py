def perform(selected_object):
    grasp, wrist = sample_grasp_pose(selected_object)
    open_gripper()
    goto_pose(grasp, wrist, z_approach=0.06)

perform(selected_object)
