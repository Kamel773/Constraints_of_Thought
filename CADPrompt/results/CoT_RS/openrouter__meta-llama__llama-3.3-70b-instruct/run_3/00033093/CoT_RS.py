from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(1.16102, 0.0729).extrude(1.5)

# Cut out two small symmetric holes
result = result.faces("+Z").workplane().center(0.252909 - 1.16102/2, 0).hole(0.072899/2)
result = result.faces("+Z").workplane().center(0.127776 - 0.0729/2 + 1.16102/2, 0).hole(0.072899/2)

# Move the holes to the specified position from the top of the rectangle
result = result.faces("+Z").workplane(-0.595655).rect(1.16102,0.0729).cutThruAll()

# Save the output as an STL file
result.val().exportStl("CoT_RS.stl")