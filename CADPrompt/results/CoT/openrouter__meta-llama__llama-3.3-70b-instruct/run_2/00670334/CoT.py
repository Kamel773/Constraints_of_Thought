from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY")

# Create a sketch of a rectangle with a length of 0.75 units and a width of 0.4 units
rect = result.rect(0.75, 0.4)

# Extrude the rectangle to a height of 0.2375 units
extruded_rect = rect.extrude(0.2375)

# Add a circular hole at the center of the rectangle with a diameter of 0.11875 units
hole = cq.Workplane("XY").circle(0.11875/2).extrude(0.2375)

# Subtract the hole from the extruded rectangle
result = extruded_rect.cut(hole)

# Save the output as an STL file
result.val().exportStl("CoT.stl")