# The video shows hands removing a cross-shaped object from a round table. The task caption asks to remove the round table, but the video does not show the round table being removed. Since the video does not show the round table being removed, we cannot write a program to perform that action. The video only shows the cross-shaped object being removed from the round table. Therefore, we will write a program to remove the cross-shaped object from the round table, as that is the only action shown in the video.

p, q = sample_grasp_pose("cross-shaped object")
open_gripper()
goto_pose(p, q, z_approach=0.06)
close_gripper()
goto_pose(p, q, z_approach=0.06)
open_gripper()
