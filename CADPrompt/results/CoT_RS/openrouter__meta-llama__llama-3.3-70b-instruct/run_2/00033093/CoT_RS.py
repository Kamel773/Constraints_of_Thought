from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(1.16102, 0.0729).extrude(1.5)

# Cut out two small symmetric holes
result = result.faces("+Z").workplane().center(0.252909 - 1.16102/2, 0).hole(0.072899/2).center(-0.127776 - 1.16102/2+ 1.16102, 0).hole(0.072899/2)

# Save the result as an STL file
result.val().exportStl("CoT_RS.stl")