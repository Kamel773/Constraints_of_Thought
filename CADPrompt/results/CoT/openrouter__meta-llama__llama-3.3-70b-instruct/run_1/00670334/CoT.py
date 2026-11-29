from cadquery import cq

# Create a sketch of a rectangle
rect = cq.Workplane("XY").rect(0.75, 0.4)

# Extrude the rectangle to a height of 0.2375 units
extruded_rect = rect.extrude(0.2375)

# Add a circular hole at the center of the rectangle with a diameter of 0.11875 units
result = extruded_rect.faces("+Z").hole(0.059375)

# Save the result as an STL file
result.val().exportStl("CoT.stl")