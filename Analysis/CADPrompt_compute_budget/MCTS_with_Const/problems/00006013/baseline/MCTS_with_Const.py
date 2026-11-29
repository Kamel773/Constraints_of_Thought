import cadquery as cq
# Step 1: Create a rectangle with length 0.42 and width 0.75 on the XY plane
result = cq.Workplane("XY").rect(0.42, 0.75)
# Step 2: Extrude the rectangle by 0.015 units perpendicular to the XY plane
result = result.extrude(0.015)
# Step 3 & 4: Ensure the result is a single valid solid
if not result.val().isValid():
    raise ValueError("Resulting solid is not valid.")
# Export the final solid as STL
result.val().exportStl("MCTS_with_Const.stl")