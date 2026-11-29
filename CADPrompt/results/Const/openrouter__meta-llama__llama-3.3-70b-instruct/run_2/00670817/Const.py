from cadquery import cq

# Create a sketch of a circle with a specific diameter
result = cq.Workplane("XY").circle(1.5 / 2).extrude(0.113636)

# Create a sketch of a circular hole at the center of the cylinder
hole = cq.Workplane("XY").circle(0.738636 / 2).extrude(0.113636)

# Subtract the hole from the cylinder
result = result.cut(hole)

# Export the result as an STL file
result.val().exportStl("Const.stl")