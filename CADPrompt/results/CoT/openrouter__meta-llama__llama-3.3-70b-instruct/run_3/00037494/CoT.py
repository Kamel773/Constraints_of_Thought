from cadquery import cq

# Create a workplane in the X-Z plane
result = cq.Workplane("XZ").rect(0.23077, 0.23077).extrude(0.75, combine=True)

# Calculate the dimensions of the smaller square
smaller_square_dim = 0.23077 - 2 * 0.023077

# Create a workplane in the X-Z plane for the hole
hole = cq.Workplane("XZ").rect(smaller_square_dim, smaller_square_dim).extrude(-0.75, combine=True)

# Subtract the hole from the original extrusion
result = result.cut(hole)

# Save the result as an STL file
result.val().exportStl("CoT.stl")