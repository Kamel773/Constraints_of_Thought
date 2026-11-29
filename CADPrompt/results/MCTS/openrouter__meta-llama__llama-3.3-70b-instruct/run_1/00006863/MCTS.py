from cadquery import cq

# Step 1: Sketch a rectangle centered at the origin with a length of 0.66788 units and a width of 0.75 units in the XY plane.
rect = cq.Workplane("XY").rect(0.66788, 0.75, centered=True)

# Step 2: Extrude the sketched rectangle to a height of 0.32847 units in the positive Z direction.
extruded_rect = rect.extrude(0.32847)

# Step 3: Position the extruded rectangle to ensure it remains centered at the origin in the XY plane after extrusion.
# This step is implicitly handled by CadQuery as it maintains the centering from the sketch.
result = extruded_rect

# Save the output as an STL file
result.val().exportStl("MCTS.stl")