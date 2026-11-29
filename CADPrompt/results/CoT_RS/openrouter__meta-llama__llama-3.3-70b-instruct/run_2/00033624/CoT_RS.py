from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(0.21429, 0.75).extrude(0.21429)

# Create two cylindrical holes
result = result.faces("+Z").fillet(0.01)
result = result.faces("XY").hole(0.026855, 0.21429)

# Position the holes close to each end of the rectangle
hole1 = result.faces("XY").workplane().center(-0.3515, 0.375).hole(0.026855, 0.21429)
hole2 = result.faces("XY").workplane().center(0.3515, 0.375).hole(0.026855, 0.21429)

# Combine the results
result = hole1.union(hole2)

# Save the output
result.val().exportStl("CoT_RS.stl")