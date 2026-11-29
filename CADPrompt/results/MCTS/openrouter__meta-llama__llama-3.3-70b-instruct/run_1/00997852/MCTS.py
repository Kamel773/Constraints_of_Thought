from cadquery import cq

# Step 1: Create the base rectangle
base_rect = cq.Workplane("XY").rect(1.5, 0.153061).extrude(0.918367)

# Step 2: Sketch the smaller rectangle centered on top of the base
smaller_rect = cq.Workplane("XY").rect(1.43878, 0.841837).extrude(0.229592)

# To center the smaller rectangle, we need to calculate its position
smaller_rect = smaller_rect.translate((0, 0, 0.918367))

# Step 3 & 4: Union the base and the extruded smaller rectangle to form a single object
result = base_rect.union(smaller_rect)

# Save the result as an STL file
result.val().exportStl("MCTS.stl")