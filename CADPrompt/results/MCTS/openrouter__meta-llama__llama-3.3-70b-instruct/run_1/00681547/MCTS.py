from cadquery import cq

# Step 1: Sketch a rectangle with dimensions 0.043025 units in length and 0.985934 units in width.
result = cq.Workplane("XY").rect(0.043025, 0.985934)

# Step 2: Cut off the top two corners of the rectangle to form an irregular hexagon by removing right-angled triangles with specified dimensions.
top_edge_length = 0.985934 - 1.19693
width_cut = (0.985934 - 0.563939) / 2
result = result.vertices("<|X|").fillet(top_edge_length)
result = result.vertices("<|Y|").fillet(width_cut)

# Step 3: Extrude the irregular hexagonal sketch by 1.39258 units to form the 3D tile.
result = result.extrude(1.39258)

# Save the output with.val().exportStl("MCTS.stl")
result.val().exportStl("MCTS.stl")