from cadquery import cq

# Create a new CadQuery assembly
result = cq.Workplane("XY").rect(0.75, 0.5).extrude(0.75)

# Create a cutout using a smaller rectangle
result = result.faces("+Z").workplane().rect(0.25, 0.5).cutThruAll()

# Save the result to an STL file
result = result.val().exportStl("CoT_RS.stl")