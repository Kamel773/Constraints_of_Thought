from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(1.16102, 0.0729).extrude(1.5)

# Cut out two small symmetric holes
result = (result.faces("+Z").workplane().center(0.252909 - 1.1612/2, 0).circle(0.072899/2).cutThruAll()
       .faces("+Z").workplane().center(-0.127776 - 1.16102/2+ 1.16102, 0).circle(0.072899/2).cutThruAll())

# Position the holes 0.595655units from the top of the rectangle
result = result.faces("+Z").workplane(-0.595655).rect(1.16102, 0.0729).extrude(0.595655)

# Save the result as an STL file
result.val().exportStl("CoT.stl")