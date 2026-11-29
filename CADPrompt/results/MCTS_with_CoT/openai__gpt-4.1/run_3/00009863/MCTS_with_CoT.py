import cadquery as cq
length = 1.5
width = 0.83721
height = 0.07849
# Step 1: Create a rectangle centered on XY
result = cq.Workplane("XY").rect(length, width, centered=True)
# Step 2: Extrude the rectangle to the specified height
result = result.extrude(height)
# Step 3: Ensure the base is centered on the origin in the XY plane (default behavior)
result.val().exportStl("MCTS_with_CoT.stl")