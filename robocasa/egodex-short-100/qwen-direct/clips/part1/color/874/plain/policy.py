# Grasp the crayon from the box
crayon_pose = sample_grasp_pose("crayon")
goto_pose(crayon_pose[0], crayon_pose[1])
close_gripper()

# Color on the coloring page
coloring_page_pose = sample_grasp_pose("coloring_page")
goto_pose(coloring_page_pose[0], coloring_page_pose[1])
# Color the page (simulate coloring action)
# Note: Actual coloring requires multiple strokes and is not directly executable
# For simplicity, we assume the coloring is done and the crayon is now on the table

# Put the crayon on the table
table_pose = sample_grasp_pose("table")
goto_pose(table_pose[0], table_pose[1])
open_gripper()
