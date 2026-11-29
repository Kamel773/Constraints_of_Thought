from cadquery import cq

# Step 1: Sketch the larger rectangle in the X-Y plane
larger_rect = cq.Workplane("XY").rect(0.416808, 0.033235)

# Step 2: Extrude the larger rectangle sketch to a height of 0.75 units
larger_rect = larger_rect.extrude(0.75)

# Step 3: Sketch the smaller rectangle in the Y-Z plane
smaller_rect = cq.Workplane("YZ").rect(0.065736, 0.211685)

# Rotate and translate the smaller rectangle to connect at one edge to the larger rectangle
smaller_rect = smaller_rect.rotate((0,0,1), (0,0,0), 90).translate((0, 0.033235/2 + 0.0065309, 0))

# Step 4: Extrude the smaller rectangle sketch to a height of 0.411987 units
smaller_rect = smaller_rect.extrude(0.411987)

# Combine the larger and smaller rectangles
result = larger_rect.union(smaller_rect)

# Export the result as an STL file
result.val().exportStl("MCTS.stl")