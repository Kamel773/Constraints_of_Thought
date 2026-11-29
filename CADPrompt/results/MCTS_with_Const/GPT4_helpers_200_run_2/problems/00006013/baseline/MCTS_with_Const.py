import cadquery as cq
# Step 1: Create a rectangle with a length of 0.42 units and a width of 0.75 units on the base plane
wp = cq.Workplane("XY").rect(0.42, 0.75)
# Step 2: Extrude the rectangle profile by 0.015 units perpendicular to the base plane
result = wp.extrude(0.015)
# Step 3: Export the single solid body as STL
result.val().exportStl("MCTS_with_Const.stl")