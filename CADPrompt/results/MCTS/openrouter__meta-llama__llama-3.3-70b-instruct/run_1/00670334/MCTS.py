from cadquery import cq

# Create a sketch of a rectangle with a length of 0.75 units and a width of 0.4 units.
rect = cq.Workplane("XY").rect(0.75, 0.4)

# Extrude the rectangular sketch to a height of 0.2375 units.
extruded_rect = rect.extrude(0.2375)

# Create a circular hole at the center of the extruded rectangle with a diameter of 0.11875 units.
result = extruded_rect.faces("+Z").hole(0.11875 / 2)

# Save the output as an STL file
result.val().exportStl("MCTS.stl")