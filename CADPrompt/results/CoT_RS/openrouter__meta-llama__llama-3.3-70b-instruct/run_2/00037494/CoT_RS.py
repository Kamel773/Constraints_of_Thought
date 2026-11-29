from cadquery import cq

# Create a workplane in the X-Z plane
result = cq.Workplane("XZ")

# Create a sketch of a square with dimensions 0.23077 by 0.23077 units
result = result.rect(0.23077, 0.23077)

# Extrude the square 0.75 units along the Y-axis
result = result.extrude(0.75)

# Create a workplane in the X-Z plane at the same position as the original square
hole = cq.Workplane("XZ")

# Create a sketch of a slightly smaller square, specifically 0.18462 by 0.18462 units
hole = hole.rect(0.18462, 0.18462)

# Extrude the smaller square negatively along the Y-axis by 0.75 units to create a hole
hole = hole.extrude(-0.75)

# Subtract the hole from the original extrusion
result = result.cut(hole)

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")