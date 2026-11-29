from cadquery import cq

# Step 1: Sketch a rectangle with a length of 0.75 units and a width of 0.375 units.
rect = cq.Workplane("XY").rect(0.75, 0.375)

# Step 2: Extrude the sketched rectangle to a height of 0.015611 units.
extruded_rect = rect.extrude(0.015611)

# Step 3: Create a circular hole with a diameter of 0.09375 units at the top right corner of the extruded rectangle, offset by 0.015625 units from both the right and top edges.
hole = cq.Workplane("XY").circle(0.09375/2).extrude(0.015611)
hole = hole.translate((0.75 - 0.09375/2 - 0.015625, 0.375 - 0.09375/2 - 0.015625, 0))

# Step 4: Subtract the circular hole from the extruded rectangle to create the final object with the desired hole.
result = extruded_rect.cut(hole)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")