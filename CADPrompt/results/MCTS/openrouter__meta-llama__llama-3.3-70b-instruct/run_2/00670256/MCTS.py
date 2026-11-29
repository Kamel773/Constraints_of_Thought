from cadquery import cq

# Step 1: Sketch a rectangle with outer dimensions of 0.1875 units by 0.1875 units and inner dimensions of 0.159374 units by 0.159374 units
rect = cq.Workplane("XY").rect(0.1875, 0.1875)
inner_rect = cq.Workplane("XY").rect(0.159374, 0.159374)

# Step 2: Extrude the sketch to a height of 0.75 units to create the three-dimensional pipe shape
pipe = rect.extrude(0.75) - inner_rect.extrude(0.75)

# Step 3: Rotate the extruded pipe 90 degrees around the x-axis to achieve the desired orientation
result = pipe.rotate((1, 0, 0), (0, 0, 0), 90)

# Export the result as an STL file
result.val().exportStl("MCTS.stl")