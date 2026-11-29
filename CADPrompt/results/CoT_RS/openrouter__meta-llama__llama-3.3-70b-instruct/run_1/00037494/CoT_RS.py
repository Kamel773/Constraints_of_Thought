from cadquery import cq

# Create a workplane in the X-Z plane
result = cq.Workplane("XZ")

# Create a sketch of a square with dimensions 0.23077 by0.23077 units
result = result.rect(0.23077,0.23077)

# Extrude the sketch 0.75 units along the Y-axis
result = result.extrude(0.75)

# Create a sketch of a slightly smaller square, specifically 0.18462 by0.18462units
smaller_square = cq.Workplane("XZ").rect(0.18462,0.18462)

# Extrude the smaller square negatively along the Y-axis by 0.75 units to create a hole in the original extrusion
hole = smaller_square.extrude(-0.75)

# Subtract the hole from the original extrusion to create the rectangular pipe
result = result.cut(hole)

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")