from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(0.21429, 0.75).extrude(0.21429)

# Create two cylindrical holes
result = result.faces("+Z").fillet(0.01)
result = result.faces("+Z").hole(0.05371/ 2)
result = result.faces("-Z").fillet(0.01)
result = result.faces("-Z").hole(0.05371 / 2)

# Position the holes close to the ends of the rectangle
result = result.translate((0.048699 + 0.05371/2, 0, 0))
result = result.faces("+Z").hole(0.05371/ 2)
result = result.translate((-(0.048699 + 0.5371/2 + 0.21429 - 0.048699 - 0.05371/2), 0, 0))
result = result.faces("-Z").hole(0.05371/ 2)

# Save the result to an STL file
result.val().exportStl("CoT_RS.stl")